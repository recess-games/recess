"""PCS's listeners: real TCP connections on 127.0.0.1, on ports the system
picks, so tests never clash with a running daemon."""

import socket
import threading
import time

import pytest

from recess import constants
from recess.host import pcs
from recess.proto.defs.play.games.battlestar.service.v1.proto import ipc_pb2
from tests.support import free_port, wait_for

TIMEOUT = 5


class Connections:
    """Collects what a Listener hands over, and lets a test wait for the n-th one."""

    def __init__(self):
        self.items: list[socket.socket] = []
        self._cond = threading.Condition()

    def __call__(self, conn: socket.socket) -> None:
        with self._cond:
            self.items.append(conn)
            self._cond.notify_all()

    def wait(self, n: int) -> socket.socket:
        with self._cond:
            assert self._cond.wait_for(lambda: len(self.items) >= n, TIMEOUT), "no connection"
            return self.items[n - 1]


@pytest.fixture
def listener():
    made = []

    def make(port=None, on_connection=None):
        conns = on_connection or Connections()
        port = port or free_port()
        lst = pcs.Listener("127.0.0.1", port, conns)
        lst.start()
        made.append(lst)
        return lst, port, conns

    yield make
    for lst in made:
        lst.close()


def connect(port: int) -> socket.socket:
    client = socket.create_connection(("127.0.0.1", port), timeout=TIMEOUT)
    client.settimeout(TIMEOUT)
    return client


def closed_by_peer(client: socket.socket) -> bool:
    try:
        return client.recv(1) == b""
    except ConnectionResetError:
        return True


# --- the bridge address ---------------------------------------------------------------------


def test_bridge_address_reads_an_interfaces_ipv4_address():
    assert pcs.bridge_address("lo") == "127.0.0.1"


def test_bridge_address_fails_without_the_interface():
    with pytest.raises(OSError):
        pcs.bridge_address("nosuchif0")


# --- one listener ---------------------------------------------------------------------------


def test_a_connection_is_handed_over(listener):
    _, port, conns = listener()
    client = connect(port)
    conn = conns.wait(1)
    client.sendall(b"hello")
    assert conn.recv(5) == b"hello"
    client.close()


def test_accepted_connections_get_keepalive(listener):
    _, port, conns = listener()
    connect(port)
    conn = conns.wait(1)
    assert conn.getsockopt(socket.SOL_SOCKET, socket.SO_KEEPALIVE) == 1
    assert conn.getsockopt(socket.IPPROTO_TCP, socket.TCP_KEEPIDLE) == pcs.KEEPALIVE_IDLE
    assert conn.getsockopt(socket.IPPROTO_TCP, socket.TCP_KEEPINTVL) == pcs.KEEPALIVE_INTERVAL
    assert conn.getsockopt(socket.IPPROTO_TCP, socket.TCP_KEEPCNT) == pcs.KEEPALIVE_COUNT
    # A dead peer is noticed within about 10 s.
    assert pcs.KEEPALIVE_IDLE + pcs.KEEPALIVE_INTERVAL * pcs.KEEPALIVE_COUNT <= 10


def test_a_new_connection_replaces_the_old_one(listener):
    """PCS connects again after every restart: the old connection is closed."""
    _, port, conns = listener()
    first = connect(port)
    conns.wait(1)
    second = connect(port)
    conns.wait(2)
    assert closed_by_peer(first)
    second.sendall(b"x")
    assert conns.items[1].recv(1) == b"x"


def test_close_stops_a_blocked_accept_promptly(listener):
    lst, port, _ = listener()
    time.sleep(0.05)  # the thread is in accept()
    start = time.monotonic()
    lst.close()
    assert time.monotonic() - start < 1
    assert not lst._thread.is_alive()
    with pytest.raises(OSError):
        connect(port)


def test_close_drops_the_current_connection(listener):
    lst, port, conns = listener()
    client = connect(port)
    conns.wait(1)
    lst.close()
    assert closed_by_peer(client)


def test_close_twice_is_harmless(listener):
    lst, _, _ = listener()
    lst.close()
    lst.close()


def test_a_taken_port_fails_at_construction(listener):
    _, port, _ = listener()
    with pytest.raises(OSError):
        pcs.Listener("127.0.0.1", port, Connections())


def test_the_port_can_be_bound_again_right_after_close(listener):
    """A restarted daemon must not wait for TIME_WAIT to end."""
    lst, port, conns = listener()
    client = connect(port)
    conns.wait(1)
    lst.close()
    client.close()
    listener(port=port)


def test_accept_continues_after_the_callback(listener):
    _, port, conns = listener()
    for n in range(1, 4):
        connect(port)
        conns.wait(n)


# --- both ports -----------------------------------------------------------------------------


@pytest.fixture
def link(ports):
    made = pcs.PcsLink("127.0.0.1")
    made.start()
    yield made
    made.close()


def test_link_is_connected_only_once_both_ports_are(link, ports):
    recv, send = ports
    assert not link.connected
    pcs_reads = connect(recv)  # kept: a dropped client socket closes, and PCS "leaves"
    time.sleep(0.1)
    assert not link.connected
    pcs_writes = connect(send)
    assert wait_for(lambda: link.connected)
    pcs_reads.close(), pcs_writes.close()


def test_link_writes_on_the_recv_port_and_reads_on_the_send_port(ports):
    """The host writes where PCS receives (50050) and reads where PCS sends (50051)."""
    recv, send = ports
    received = []
    made = pcs.PcsLink("127.0.0.1", on_datagram=received.append)
    made.start()
    try:
        pcs_reads = connect(recv)
        pcs_writes = connect(send)
        assert wait_for(lambda: made.connected)
        made.send(ipc_pb2.Datagram(request_id="1"))
        assert pcs.read_frame(pcs_reads) == ipc_pb2.Datagram(request_id="1").SerializeToString()
        pcs_writes.sendall(pcs.frame(ipc_pb2.Datagram(request_id="PCS-1")))
        assert wait_for(lambda: [d.request_id for d in received] == ["PCS-1"])
    finally:
        made.close()


def test_link_uses_the_real_ports_by_default():
    assert (constants.PCS_RECV_PORT, constants.PCS_SEND_PORT) == (50050, 50051)


def test_link_binds_the_bridge_address_by_default(ports, monkeypatch):
    monkeypatch.setattr(pcs, "bridge_address", lambda interface=pcs.BRIDGE: "127.0.0.1")
    made = pcs.PcsLink()
    try:
        assert all(lst._sock.getsockname()[0] == "127.0.0.1" for lst in made._listeners)
    finally:
        made.close()


def test_link_fails_whole_when_a_port_is_taken(ports):
    recv, send = ports
    with socket.socket() as taken:
        taken.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        taken.bind(("127.0.0.1", send))
        taken.listen()
        with pytest.raises(OSError):
            pcs.PcsLink("127.0.0.1")
    # The other port's listener didn't stay behind.
    pcs.Listener("127.0.0.1", recv, Connections()).close()


def test_link_close_stops_both_listeners(ports):
    recv, send = ports
    made = pcs.PcsLink("127.0.0.1")
    made.start()
    made.close()
    for port in (recv, send):
        with pytest.raises(OSError):
            connect(port)


def test_link_is_not_connected_after_close(ports):
    recv, send = ports
    made = pcs.PcsLink("127.0.0.1")
    made.start()
    pcs_reads, pcs_writes = connect(recv), connect(send)
    assert wait_for(lambda: made.connected)
    made.close()
    assert not made.connected
    assert closed_by_peer(pcs_reads) and closed_by_peer(pcs_writes)


def test_an_old_connection_ending_leaves_the_new_pair_alone(link, ports):
    """The reader thread of a replaced connection reports its own socket: no effect."""
    recv, send = ports
    clients = [connect(recv), connect(send)]
    assert wait_for(lambda: link.connected)
    old_reader = link._reader
    clients.append(connect(send))  # PCS reconnected on the send port
    assert wait_for(lambda: link._reader is not old_reader)
    link._disconnected(old_reader)
    assert link.connected


def test_the_current_connection_ending_clears_both(link, ports):
    recv, send = ports
    pcs_reads = connect(recv)
    pcs_writes = connect(send)  # kept open: only the link's own call may end it
    assert wait_for(lambda: link.connected)
    link._disconnected(link._reader)
    assert not link.connected
    assert closed_by_peer(pcs_reads)  # the writer went with it
    assert closed_by_peer(pcs_writes)  # and the reader itself
