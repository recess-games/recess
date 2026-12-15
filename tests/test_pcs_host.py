"""PCS requests: ids, replies matched by response_to, the terminal reply,
UnknownMessageResponse, timeouts and disconnects. A fake PCS on real local connections plays its
side; each request runs on a background thread so the test can answer it."""

import socket
import time
from concurrent.futures import Future, ThreadPoolExecutor

import pytest

from recess.host import pcs
from recess.host.pcs_host import PcsHost, RequestError, UnknownMessage
from recess.proto.defs.play.games.battlestar.service.v1.proto import ipc_pb2
from tests.support import FakePcs, wait_for

TIMEOUT = 5


def locale_request() -> ipc_pb2.Datagram:
    d = ipc_pb2.Datagram()
    d.set_locale_request.SetInParent()
    return d


def reply(to: str, terminal: bool = True, body: str = "empty_response") -> ipc_pb2.Datagram:
    d = ipc_pb2.Datagram(response_to=to, terminal_response=terminal)
    getattr(d, body).SetInParent()
    return d


@pytest.fixture
def host(ports):
    made = PcsHost("127.0.0.1")
    made.start()
    yield made
    made.close()


@pytest.fixture
def fake(host, ports):
    made = FakePcs(*ports)
    assert wait_for(lambda: host.link.connected)
    yield made
    made.close()


@pytest.fixture
def background():
    with ThreadPoolExecutor(max_workers=4) as pool:
        yield pool


def ask(background, host, datagram=None, timeout=TIMEOUT) -> Future:
    return background.submit(host.request, datagram or locale_request(), timeout)


# --- ids ------------------------------------------------------------------------------------


def test_requests_are_numbered_from_1(host, fake, background):
    for n in ("1", "2", "3"):
        result = ask(background, host)
        sent = fake.receive()
        assert sent.request_id == n
        fake.send(reply(n))
        result.result(TIMEOUT)


def test_the_request_goes_out_as_given_with_its_id(host, fake, background):
    request = locale_request()
    result = ask(background, host, request)
    sent = fake.receive()
    expected = ipc_pb2.Datagram()
    expected.CopyFrom(request)
    expected.request_id = "1"
    assert sent == expected
    fake.send(reply("1"))
    result.result(TIMEOUT)


def test_the_callers_datagram_is_left_unchanged(host, fake, background):
    request = locale_request()
    result = ask(background, host, request)
    fake.receive()
    fake.send(reply("1"))
    result.result(TIMEOUT)
    assert request.request_id == ""


def test_ids_stay_unique_across_threads(host, fake, background):
    results = [ask(background, host) for _ in range(4)]
    ids = [fake.receive().request_id for _ in range(4)]
    assert sorted(ids, key=int) == ["1", "2", "3", "4"]
    fake.send(*(reply(i) for i in ids))
    for result in results:
        result.result(TIMEOUT)


# --- replies --------------------------------------------------------------------------------


def test_a_terminal_reply_is_returned(host, fake, background):
    result = ask(background, host)
    fake.receive()
    fake.send(reply("1"))
    assert result.result(TIMEOUT) == [reply("1")]


def test_progress_replies_are_collected_until_the_terminal_one(host, fake, background):
    result = ask(background, host)
    fake.receive()
    fake.send(reply("1", terminal=False), reply("1", terminal=False))
    time.sleep(0.1)
    assert not result.done()  # still waiting for the terminal reply
    fake.send(reply("1"))
    replies = result.result(TIMEOUT)
    assert [r.terminal_response for r in replies] == [False, False, True]


def test_replies_go_to_their_own_request(host, fake, background):
    first, second = ask(background, host), ask(background, host)
    ids = {fake.receive().request_id, fake.receive().request_id}
    assert ids == {"1", "2"}
    reply_to_2 = reply("2")
    reply_to_2.request_id = "PCS-9"  # PCS's own id on its reply: irrelevant to matching
    fake.send(reply_to_2, reply("1", body="empty_response"))
    assert first.result(TIMEOUT) == [reply("1")]
    assert second.result(TIMEOUT) == [reply_to_2]


def test_unknown_message_response_is_an_error(host, fake, background):
    result = ask(background, host)
    fake.receive()
    fake.send(reply("1", terminal=False, body="unknown_message_response"))
    with pytest.raises(UnknownMessage, match="request 1"):
        result.result(TIMEOUT)
    assert issubclass(UnknownMessage, RequestError)


def test_no_terminal_reply_times_out(host, fake, background):
    result = ask(background, host, timeout=0.2)
    fake.receive()
    fake.send(reply("1", terminal=False))
    with pytest.raises(TimeoutError, match="request ?1"):
        result.result(TIMEOUT)


def test_a_late_reply_after_a_timeout_is_ignored(host, fake, background):
    result = ask(background, host, timeout=0.2)
    fake.receive()
    with pytest.raises(TimeoutError):
        result.result(TIMEOUT)
    fake.send(reply("1"))  # too late
    nxt = ask(background, host)
    assert fake.receive().request_id == "2"
    fake.send(reply("2"))
    assert nxt.result(TIMEOUT) == [reply("2")]
    assert host.link.connected


def test_a_reply_to_an_unknown_id_is_ignored(host, fake, background):
    fake.send(reply("99"))
    result = ask(background, host)
    fake.receive()
    fake.send(reply("1"))
    assert result.result(TIMEOUT) == [reply("1")]


def test_finished_requests_leave_nothing_behind(host, fake, background):
    ok = ask(background, host)
    fake.receive()
    fake.send(reply("1"))
    ok.result(TIMEOUT)
    late = ask(background, host, timeout=0.1)
    fake.receive()
    with pytest.raises(TimeoutError):
        late.result(TIMEOUT)
    assert host._pending == {}


# --- disconnects ----------------------------------------------------------------------------


def test_a_request_without_pcs_fails_at_once(host):
    start = time.monotonic()
    with pytest.raises(pcs.Disconnected):
        host.request(locale_request(), timeout=TIMEOUT)
    assert time.monotonic() - start < 1
    assert host._pending == {}


def test_pcs_leaving_fails_waiting_requests_at_once(host, fake, background):
    results = [ask(background, host, timeout=30) for _ in range(2)]
    fake.receive(), fake.receive()
    start = time.monotonic()
    fake.close()
    for result in results:
        with pytest.raises(pcs.Disconnected, match="before replying"):
            result.result(TIMEOUT)
    assert time.monotonic() - start < 2  # not the 30 s timeout


def test_close_fails_waiting_requests(host, fake, background):
    result = ask(background, host, timeout=30)
    fake.receive()
    host.close()
    with pytest.raises(pcs.Disconnected):
        result.result(TIMEOUT)


def test_after_a_reconnect_requests_work_again(host, ports, fake, background):
    fake.close()
    assert wait_for(lambda: not host.link.connected)
    again = FakePcs(*ports)
    try:
        assert wait_for(lambda: host.link.connected)
        result = ask(background, host)
        sent = again.receive()
        again.send(reply(sent.request_id))
        assert result.result(TIMEOUT) == [reply(sent.request_id)]
    finally:
        again.close()


# --- the link's disconnect hook -------------------------------------------------------------


def test_the_link_reports_a_disconnect_once(ports):
    calls = []
    link = pcs.PcsLink("127.0.0.1", on_disconnect=lambda: calls.append(1))
    link.start()
    try:
        fake = FakePcs(*ports)
        assert wait_for(lambda: link.connected)
        fake.close()
        assert wait_for(lambda: calls == [1])
        link.close()  # nothing left to lose: no second call
        time.sleep(0.1)
        assert calls == [1]
    finally:
        link.close()


def test_closing_an_unconnected_link_reports_nothing(ports):
    calls = []
    link = pcs.PcsLink("127.0.0.1", on_disconnect=lambda: calls.append(1))
    link.start()
    link.close()
    assert calls == []


def test_messages_from_pcs_itself_are_not_replies(host, fake, background):
    """PCS's own traffic (state, telemetry) never completes a request."""
    result = ask(background, host)
    fake.receive()
    own = ipc_pb2.Datagram(request_id="PCS-1")
    own.pcs_state.SetInParent()
    fake.send(own)
    time.sleep(0.1)
    assert not result.done()
    fake.send(reply("1"))
    assert result.result(TIMEOUT) == [reply("1")]


def test_a_handler_never_blocks_the_reader(host, fake, background):
    """Replies arrive on the reader thread: it must stay free for the next frame."""
    results = [ask(background, host) for _ in range(3)]
    ids = [fake.receive().request_id for _ in range(3)]
    fake.send(*(reply(i) for i in reversed(ids)))
    for result in results:
        assert len(result.result(TIMEOUT)) == 1


# --- binding happens in start() -------------------------------------------------------------


def test_nothing_is_bound_before_start(ports):
    made = PcsHost("127.0.0.1")
    try:
        assert made.link is None and not made.connected
        for port in ports:  # both still free
            with socket.socket() as s:
                s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
                s.bind(("127.0.0.1", port))
    finally:
        made.close()  # harmless before start


def test_a_request_before_start_fails_at_once():
    made = PcsHost("127.0.0.1")
    with pytest.raises(pcs.Disconnected):
        made.request(locale_request(), timeout=TIMEOUT)
    assert made._pending == {}


def test_start_reports_an_address_it_cant_bind(ports):
    made = PcsHost("192.0.2.1")  # TEST-NET: not an address of this machine
    with pytest.raises(OSError):
        made.start()
    assert made.link is None


def test_the_bridge_is_looked_up_at_start(ports, monkeypatch):
    looked_up = []

    def bridge(interface=pcs.BRIDGE):
        looked_up.append(interface)
        return "127.0.0.1"

    monkeypatch.setattr(pcs, "bridge_address", bridge)
    made = PcsHost()
    assert looked_up == []
    made.start()
    try:
        assert looked_up == [pcs.BRIDGE]
    finally:
        made.close()
