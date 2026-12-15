"""PCS framing: a 4-byte big-endian length, then one Datagram. Pure framing
on socket pairs, then the reader thread and send() over real local connections."""

import threading
import time

import pytest

from recess.host import pcs
from recess.proto.defs.play.games.battlestar.service.v1.proto import ipc_pb2
from tests.support import FakePcs, wait_for

TIMEOUT = 5


def datagram(request_id: str, **body) -> ipc_pb2.Datagram:
    d = ipc_pb2.Datagram(request_id=request_id)
    for name, value in body.items():
        getattr(d, name).CopyFrom(value)
    return d


def pcs_state(n: int) -> ipc_pb2.Datagram:
    return datagram(f"PCS-{n}", pcs_state=ipc_pb2.PlayClientServiceState())


class ChunkedSocket:
    """A socket stand-in whose recv() hands out at most `chunk` bytes at a time."""

    def __init__(self, data: bytes, chunk: int):
        self.data, self.chunk = data, chunk

    def recv(self, n: int) -> bytes:
        assert n > 0, f"recv({n})"
        out, self.data = self.data[: min(n, self.chunk)], self.data[min(n, self.chunk) :]
        return out


# --- frames ---------------------------------------------------------------------------------


def test_frame_is_a_big_endian_length_then_the_datagram():
    d = pcs_state(1)
    payload = d.SerializeToString()
    assert pcs.frame(d) == len(payload).to_bytes(4, "big") + payload
    assert pcs.frame(d)[:4] == b"\x00\x00\x00" + bytes([len(payload)])


def test_an_empty_datagram_is_a_zero_length_frame():
    assert pcs.frame(ipc_pb2.Datagram()) == b"\x00\x00\x00\x00"


@pytest.mark.parametrize("chunk", [1, 2, 3, 5, 4096])
def test_read_frame_reassembles_however_recv_splits_the_bytes(chunk):
    frames = pcs.frame(pcs_state(1)) + pcs.frame(pcs_state(2))
    conn = ChunkedSocket(frames, chunk)
    assert ipc_pb2.Datagram.FromString(pcs.read_frame(conn)) == pcs_state(1)
    assert ipc_pb2.Datagram.FromString(pcs.read_frame(conn)) == pcs_state(2)
    assert conn.data == b""  # nothing read beyond the second frame


def test_read_frame_reads_a_large_frame():
    big = datagram("PCS-1", guest_log_events_request=ipc_pb2.GuestLogEventsRequest())
    big.request_id = "x" * 300_000
    conn = ChunkedSocket(pcs.frame(big), 65_536)
    assert ipc_pb2.Datagram.FromString(pcs.read_frame(conn)).request_id == big.request_id


def test_read_frame_reads_a_zero_length_frame():
    assert pcs.read_frame(ChunkedSocket(b"\x00\x00\x00\x00", 4)) == b""


@pytest.mark.parametrize("data", [b"", b"\x00\x00", b"\x00\x00\x00\x05abc"])
def test_read_frame_reports_a_stream_ending_midway(data):
    with pytest.raises(pcs.Disconnected):
        pcs.read_frame(ChunkedSocket(data, 1))


def test_read_frame_refuses_an_absurd_length():
    data = (pcs.MAX_FRAME + 1).to_bytes(4, "big")
    with pytest.raises(pcs.Disconnected, match="out of step"):
        pcs.read_frame(ChunkedSocket(data, 4))


def test_read_frame_accepts_the_largest_allowed_length():
    conn = ChunkedSocket(pcs.MAX_FRAME.to_bytes(4, "big") + b"\0" * pcs.MAX_FRAME, 1 << 20)
    assert len(pcs.read_frame(conn)) == pcs.MAX_FRAME


def test_disconnected_is_not_an_oserror():
    """Callers tell "PCS hung up" from a network failure."""
    assert not issubclass(pcs.Disconnected, OSError)


# --- the link: reading and sending ----------------------------------------------------------


class Received:
    def __init__(self, fail_on: str | None = None):
        self.items: list[ipc_pb2.Datagram] = []
        self.fail_on = fail_on
        self._cond = threading.Condition()

    def __call__(self, d: ipc_pb2.Datagram) -> None:
        with self._cond:
            self.items.append(d)
            self._cond.notify_all()
        if d.request_id == self.fail_on:
            raise RuntimeError("handler bug")

    def wait(self, n: int) -> list[ipc_pb2.Datagram]:
        with self._cond:
            assert self._cond.wait_for(lambda: len(self.items) >= n, TIMEOUT), self.items
            return self.items[:n]


@pytest.fixture
def setup(ports):
    """(link, received, connect): connect() makes a FakePcs and waits until the link has it."""
    made = []

    def make(fail_on=None):
        received = Received(fail_on)
        link = pcs.PcsLink("127.0.0.1", on_datagram=received)
        link.start()
        made.append(link)

        def connect() -> FakePcs:
            fake = FakePcs(*ports)
            assert wait_for(lambda: link.connected)
            return fake

        return link, received, connect

    yield make
    for link in made:
        link.close()


def test_datagrams_from_pcs_reach_the_callback_in_order(setup):
    _, received, connect = setup()
    fake = connect()
    fake.send_raw(b"".join(pcs.frame(pcs_state(n)) for n in range(1, 4)))
    assert [d.request_id for d in received.wait(3)] == ["PCS-1", "PCS-2", "PCS-3"]
    assert received.items[0].WhichOneof("request_body") == "pcs_state"


def test_a_frame_split_across_writes_is_reassembled(setup):
    _, received, connect = setup()
    fake = connect()
    data = pcs.frame(pcs_state(1))
    for i in range(len(data)):
        fake.send_raw(data[i : i + 1])
        time.sleep(0.001)
    assert received.wait(1) == [pcs_state(1)]


def test_an_undecodable_frame_is_skipped_and_reading_goes_on(setup):
    link, received, connect = setup()
    fake = connect()
    garbage = b"\xff\xff\xff"  # an invalid tag
    fake.send_raw(len(garbage).to_bytes(4, "big") + garbage + pcs.frame(pcs_state(2)))
    assert received.wait(1) == [pcs_state(2)]
    assert link.connected


def test_a_handler_error_does_not_drop_pcs(setup):
    """PCS never reconnects on its own: one bad message mustn't cost the connection."""
    link, received, connect = setup(fail_on="PCS-1")
    fake = connect()
    fake.send_raw(pcs.frame(pcs_state(1)) + pcs.frame(pcs_state(2)))
    assert [d.request_id for d in received.wait(2)] == ["PCS-1", "PCS-2"]
    assert link.connected


def test_an_absurd_length_drops_the_connection(setup):
    link, _, connect = setup()
    fake = connect()
    fake.send_raw((pcs.MAX_FRAME + 1).to_bytes(4, "big"))
    assert wait_for(lambda: not link.connected)


def test_pcs_closing_its_side_disconnects_both(setup):
    link, _, connect = setup()
    fake = connect()
    fake.writes.close()
    assert wait_for(lambda: not link.connected)
    assert fake.reads.recv(1) == b""  # our writer went with it


def test_a_reconnect_is_read_from_and_the_old_reader_thread_ends(setup):
    link, received, connect = setup()
    first = connect()
    first.send_raw(pcs.frame(pcs_state(1)))
    received.wait(1)
    second = connect()  # PCS restarted: both ports again
    assert wait_for(lambda: link.connected)
    second.send_raw(pcs.frame(pcs_state(2)))
    assert [d.request_id for d in received.wait(2)] == ["PCS-1", "PCS-2"]
    time.sleep(0.1)  # the replaced reader has ended, and left the new pair alone
    assert link.connected
    assert sum(t.name == "pcs-reader" for t in threading.enumerate()) == 1


def test_send_writes_one_frame_on_the_recv_port(setup):
    link, _, connect = setup()
    fake = connect()
    out = datagram("1", add_account_request=ipc_pb2.AddAccountRequest(email="a@b.c"))
    link.send(out)
    assert fake.receive() == out


def test_sends_from_many_threads_never_interleave(setup):
    link, _, connect = setup()
    fake = connect()
    big = "y" * 200_000  # several sendall() writes each

    def sender(n: int) -> None:
        for i in range(5):
            link.send(datagram(f"{n}-{i}-{big}"))

    threads = [threading.Thread(target=sender, args=(n,)) for n in range(4)]
    for t in threads:
        t.start()
    got = {fake.receive().request_id.split("-" + big)[0] for _ in range(20)}
    for t in threads:
        t.join()
    assert got == {f"{n}-{i}" for n in range(4) for i in range(5)}


def test_send_without_pcs_says_so(setup):
    link, _, _ = setup()
    with pytest.raises(pcs.Disconnected, match="isn't connected"):
        link.send(pcs_state(1))


def test_send_after_pcs_left_says_so(setup):
    link, _, connect = setup()
    fake = connect()
    fake.close()
    assert wait_for(lambda: not link.connected)
    with pytest.raises(pcs.Disconnected):
        link.send(pcs_state(1))


def test_a_failed_write_disconnects(setup, monkeypatch):
    link, _, connect = setup()
    connect()

    class Broken:
        def sendall(self, data):
            raise BrokenPipeError("gone")

        def shutdown(self, how):
            pass

        def close(self):
            pass

    real = link._writer
    link._writer = Broken()
    try:
        with pytest.raises(pcs.Disconnected, match="sending to PCS failed"):
            link.send(pcs_state(1))
        assert not link.connected
    finally:
        real.close()


def test_close_ends_the_reader_thread(setup):
    link, _, connect = setup()
    connect()
    link.close()
    assert wait_for(lambda: not any(t.name == "pcs-reader" for t in threading.enumerate()))
    assert not link.connected
