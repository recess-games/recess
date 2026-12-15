"""The daemon's control socket: commands answered over a real Unix socket,
streaming subscribers, one daemon per user, and a private socket file. A fake host stands in
for PcsHost so each test decides what PCS "says"."""

import os
import shutil
import socket
import stat
import tempfile
import threading
import time
from pathlib import Path

import pytest

from recess.core import files
from recess.host import daemon
from recess.host.control import (
    Failure,
    Replies,
    Request,
    StateAnswer,
    Status,
    Subscribe,
    decode_answer,
    encode_command,
)
from recess.host.daemon import AlreadyRunning, ControlServer, handle_command, hold_lock
from recess.host.pcs import Disconnected
from recess.host.pcs_host import AndroidState, UnknownMessage
from recess.proto.defs.play.games.battlestar.service.v1.proto import ipc_pb2
from tests.support import wait_for

TIMEOUT = 5
NO_STATE = AndroidState(connected=False, user=None, pcs=None)


def locale() -> ipc_pb2.Datagram:
    d = ipc_pb2.Datagram()
    d.set_locale_request.SetInParent()
    return d


def reply(to: str) -> ipc_pb2.Datagram:
    d = ipc_pb2.Datagram(response_to=to, terminal_response=True)
    d.empty_response.SetInParent()
    return d


def state_with(device_id: int, accounts: int = 0) -> AndroidState:
    user = ipc_pb2.AndroidUserState()
    user.user_id.SetInParent()
    user.phonesky_readiness_state.device_id = device_id
    for n in range(accounts):
        user.android_accounts.accounts.add(account_email=f"user{n}@example.com")
    return AndroidState(connected=True, user=user, pcs=ipc_pb2.PlayClientServiceState())


class FakeHost:
    """PcsHost's surface the daemon uses: state(), request(), subscribe()."""

    def __init__(self):
        self.current = NO_STATE
        self.requests: list[tuple[ipc_pb2.Datagram, float]] = []
        self.answer: list[ipc_pb2.Datagram] | Exception = [reply("1")]
        self.subscribers: list = []
        self._lock = threading.Lock()

    def state(self) -> AndroidState:
        return self.current

    def request(self, datagram, timeout):
        self.requests.append((datagram, timeout))
        if isinstance(self.answer, Exception):
            raise self.answer
        return self.answer

    def subscribe(self, callback):
        with self._lock:
            self.subscribers.append(callback)

        def unsubscribe():
            with self._lock:
                if callback in self.subscribers:
                    self.subscribers.remove(callback)

        return unsubscribe

    def change(self, state: AndroidState) -> None:
        """As PcsHost does on its reader thread: new state, then every subscriber."""
        self.current = state
        with self._lock:
            subscribers = list(self.subscribers)
        for callback in subscribers:
            callback(state)


class Client:
    def __init__(self, path: Path):
        self.sock = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
        self.sock.settimeout(TIMEOUT)
        self.sock.connect(str(path))
        self.lines = self.sock.makefile("rb")

    def send(self, line: bytes) -> None:
        self.sock.sendall(line)

    def ask(self, command) -> object:
        self.send(encode_command(command))
        return self.answer()

    def answer(self) -> object:
        line = self.lines.readline()
        assert line, "the daemon closed the connection"
        return decode_answer(line)

    def close(self) -> None:
        self.lines.close()
        self.sock.close()


@pytest.fixture
def short_dir():
    """Unix socket paths are limited to 108 bytes: pytest's tmp_path can be longer."""
    path = Path(tempfile.mkdtemp(prefix="pg-"))
    yield path
    shutil.rmtree(path, ignore_errors=True)


@pytest.fixture
def host():
    return FakeHost()


def handler_threads() -> list[threading.Thread]:
    return [t for t in threading.enumerate() if "process_request_thread" in t.name]


@pytest.fixture
def serve(short_dir, host, monkeypatch):
    """serve() starts a ControlServer on a fresh socket; all are shut down afterwards, and
    their client threads have ended: none outlives its test."""
    # Subscribers notice a closed client at their next idle check: make that quick.
    monkeypatch.setattr(daemon, "IDLE_CHECK", 0.05)
    running = []

    def start(path: Path | None = None) -> ControlServer:
        path = path or short_dir / "run" / "pcs.sock"
        path.parent.mkdir(mode=0o700, exist_ok=True)  # hold_lock makes it, in the daemon
        server = ControlServer(host, path)
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        running.append((server, thread))
        return server

    yield start
    for server, thread in running:
        if thread.is_alive():
            server.shutdown()
            thread.join(TIMEOUT)
    assert wait_for(lambda: not handler_threads()), handler_threads()


@pytest.fixture
def client(serve):
    server = serve()
    made = Client(server.path)
    yield made
    made.close()


# --- handle_command, no sockets -------------------------------------------------------------


def test_status_answers_the_current_state(host):
    host.current = state_with(42)
    assert handle_command(host, Status()) == StateAnswer(host.current)


def test_a_request_answers_pcs_replies(host):
    host.answer = [reply("1")]
    assert handle_command(host, Request(locale(), 7.0)) == Replies([reply("1")])
    assert host.requests == [(locale(), 7.0)]


@pytest.mark.parametrize(
    "error, kind",
    [
        (Disconnected("PCS isn't connected"), "Disconnected"),
        (UnknownMessage("PCS doesn't understand request 1"), "UnknownMessage"),
        (TimeoutError("no reply from PCS"), "TimeoutError"),
    ],
)
def test_request_failures_become_failure_answers(host, error, kind):
    host.answer = error
    assert handle_command(host, Request(locale())) == Failure(str(error), kind)


# --- where the socket lives -----------------------------------------------------------------


@pytest.mark.parametrize("value", [None, "", "relative/dir"])
def test_without_a_usable_runtime_dir_the_cache_is_used(monkeypatch, value):
    if value is None:
        monkeypatch.delenv("XDG_RUNTIME_DIR", raising=False)
    else:
        monkeypatch.setenv("XDG_RUNTIME_DIR", value)
    assert files.runtime_dir() == files.cache_dir()


# --- commands over the socket ---------------------------------------------------------------


def test_status_over_the_socket(client, host):
    host.current = state_with(42)
    answer = client.ask(Status())
    assert answer == StateAnswer(host.current)
    assert answer.state.device_id == "42"


def test_a_request_over_the_socket(client, host):
    host.answer = [reply("1")]
    assert client.ask(Request(locale(), timeout=3)) == Replies([reply("1")])
    assert host.requests == [(locale(), 3.0)]


def test_a_failed_request_over_the_socket(client, host):
    host.answer = UnknownMessage("PCS doesn't understand request 1")
    assert client.ask(Request(locale())) == Failure(
        "PCS doesn't understand request 1", "UnknownMessage"
    )


def test_several_commands_on_one_connection(client, host):
    assert client.ask(Status()) == StateAnswer(NO_STATE)
    assert client.ask(Request(locale())) == Replies([reply("1")])
    assert client.ask(Status()) == StateAnswer(NO_STATE)


def test_a_bad_line_is_answered_and_the_connection_goes_on(client, host):
    client.send(b"not json\n")
    assert client.answer() == Failure("not JSON", "BadMessage")
    client.send(b'{"op": "request", "datagram": {}}\n')
    answer = client.answer()
    assert isinstance(answer, Failure) and "no request" in answer.error
    assert host.requests == []  # nothing reached PCS
    assert client.ask(Status()) == StateAnswer(NO_STATE)


def test_clients_are_served_at_the_same_time(serve, host):
    """Each client has its own thread: a slow request doesn't hold up a status."""
    server = serve()
    release = threading.Event()

    def slow_request(datagram, timeout):
        release.wait(TIMEOUT)
        return [reply("1")]

    host.request = slow_request
    slow, quick = Client(server.path), Client(server.path)
    try:
        slow.send(encode_command(Request(locale())))
        assert quick.ask(Status()) == StateAnswer(NO_STATE)
        release.set()
        assert slow.answer() == Replies([reply("1")])
    finally:
        slow.close(), quick.close()


def test_a_client_leaving_before_its_answer_is_quiet(serve, host, capfd):
    """A client that goes away mid-answer is normal: no traceback from the server."""
    server = serve()
    answered = threading.Event()

    def request(datagram, timeout):
        time.sleep(0.2)  # the client leaves meanwhile
        answered.set()
        return [reply("1")] * 2000  # big enough that writing to a closed socket fails

    host.request = request
    c = Client(server.path)
    c.send(encode_command(Request(locale())))
    c.close()
    assert answered.wait(TIMEOUT)
    time.sleep(0.3)
    assert "Traceback" not in capfd.readouterr().err
    other = Client(server.path)  # and the server carries on
    try:
        assert other.ask(Status()) == StateAnswer(NO_STATE)
    finally:
        other.close()


# --- subscribe ------------------------------------------------------------------------------


def test_subscribe_sends_the_state_at_once_then_each_change(client, host):
    host.current = state_with(1)
    client.send(encode_command(Subscribe()))
    assert client.answer() == StateAnswer(state_with(1))
    assert wait_for(lambda: len(host.subscribers) == 1)
    host.change(state_with(2))
    host.change(NO_STATE)
    assert client.answer() == StateAnswer(state_with(2))
    assert client.answer() == StateAnswer(NO_STATE)


def test_every_subscriber_gets_every_change(serve, host):
    server = serve()
    clients = [Client(server.path) for _ in range(3)]
    try:
        for c in clients:
            c.send(encode_command(Subscribe()))
            c.answer()
        assert wait_for(lambda: len(host.subscribers) == 3)
        host.change(state_with(5))
        for c in clients:
            assert c.answer() == StateAnswer(state_with(5))
    finally:
        for c in clients:
            c.close()


def test_a_subscriber_that_leaves_is_unsubscribed_on_the_next_change(client, host):
    client.send(encode_command(Subscribe()))
    client.answer()
    assert wait_for(lambda: len(host.subscribers) == 1)
    client.close()
    host.change(state_with(1))  # the write may still succeed into the buffer: keep changing
    assert wait_for(lambda: host.change(state_with(2)) or not host.subscribers)


def test_a_quiet_subscriber_that_leaves_is_noticed_without_changes(serve, host, monkeypatch):
    server = serve()
    c = Client(server.path)
    c.send(encode_command(Subscribe()))
    c.answer()
    assert wait_for(lambda: len(host.subscribers) == 1)
    c.close()
    assert wait_for(lambda: not host.subscribers)  # no change was needed


def test_a_quiet_subscriber_still_there_stays_subscribed(serve, host, monkeypatch):
    server = serve()
    c = Client(server.path)
    try:
        c.send(encode_command(Subscribe()))
        c.answer()
        time.sleep(0.3)  # several idle checks
        assert len(host.subscribers) == 1
        host.change(state_with(3))
        assert c.answer() == StateAnswer(state_with(3))
    finally:
        c.close()


def test_a_subscriber_that_stops_reading_is_dropped(serve, host, monkeypatch):
    """Its socket buffer fills and sendall() blocks: after SEND_TIMEOUT it's let go, so
    neither its thread nor its queue live on."""
    monkeypatch.setattr(daemon, "SEND_TIMEOUT", 0.2)
    server = serve()
    c = Client(server.path)
    try:
        c.send(encode_command(Subscribe()))
        c.answer()
        assert wait_for(lambda: len(host.subscribers) == 1)
        big = state_with(1, accounts=2000)  # ~100 KB a line

        def flood():
            while host.subscribers:
                host.change(big)
                time.sleep(0.01)

        threading.Thread(target=flood, daemon=True).start()
        assert wait_for(lambda: not host.subscribers)
    finally:
        c.close()


def test_subscribe_ends_the_command_part_of_a_connection(client, host):
    """After subscribe the connection only streams: commands sent later aren't answered."""
    client.send(encode_command(Subscribe()))
    client.answer()
    client.send(encode_command(Status()))
    host.change(state_with(9))
    assert client.answer() == StateAnswer(state_with(9))


# --- one daemon, a private socket -----------------------------------------------------------


def test_a_second_lock_is_refused(short_dir):
    lock = short_dir / "run" / "pcs.lock"
    fd = hold_lock(lock)
    try:
        with pytest.raises(AlreadyRunning, match="another daemon is running"):
            hold_lock(lock)
    finally:
        os.close(fd)
    os.close(hold_lock(lock))  # free again once closed


def test_the_lock_makes_a_private_folder_and_file(short_dir):
    lock = short_dir / "run" / "pcs.lock"
    os.close(hold_lock(lock))
    assert stat.S_IMODE(os.stat(lock.parent).st_mode) == 0o700
    assert stat.S_IMODE(os.stat(lock).st_mode) & 0o077 == 0


def test_a_socket_left_by_a_dead_daemon_is_replaced(serve, short_dir):
    path = short_dir / "run" / "pcs.sock"
    path.parent.mkdir(mode=0o700)
    stale = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
    stale.bind(str(path))
    stale.close()  # the file stays behind, as after a crash
    server = serve(path)
    c = Client(server.path)
    try:
        assert c.ask(Status()) == StateAnswer(NO_STATE)
    finally:
        c.close()


def test_the_socket_is_for_this_user_only(serve):
    server = serve()
    mode = stat.S_IMODE(os.stat(server.path).st_mode)
    assert mode & 0o077 == 0, oct(mode)  # nothing for group or others
    assert mode & 0o600 == 0o600, oct(mode)  # and the owner can use it


def test_binding_leaves_the_umask_as_it_was(serve):
    before = os.umask(0o022)
    os.umask(before)
    serve()
    after = os.umask(before)
    os.umask(after)
    assert after == before


def test_shutdown_removes_the_socket(serve, short_dir, host):
    server = serve()
    server.shutdown()
    assert not server.path.exists()
    again = serve(server.path)  # and a new server can bind there
    c = Client(again.path)
    try:
        assert c.ask(Status()) == StateAnswer(NO_STATE)
    finally:
        c.close()


def test_shutdown_with_a_subscriber_connected_does_not_hang(serve, host):
    server = serve()
    c = Client(server.path)
    try:
        c.send(encode_command(Subscribe()))
        c.answer()
        done = threading.Event()
        threading.Thread(target=lambda: (server.shutdown(), done.set()), daemon=True).start()
        assert done.wait(TIMEOUT)
    finally:
        c.close()


# --- drain: answers in progress at shutdown -------------------------------------------------


def slow_host(host: FakeHost, release: threading.Event, started: threading.Event) -> None:
    def request(datagram, timeout):
        started.set()
        release.wait(TIMEOUT)
        return [reply("1")]

    host.request = request


def test_drain_waits_for_an_answer_in_progress(serve, host):
    server = serve()
    release, started = threading.Event(), threading.Event()
    slow_host(host, release, started)
    c = Client(server.path)
    try:
        c.send(encode_command(Request(locale())))
        assert started.wait(TIMEOUT)
        server.shutdown()
        threading.Timer(0.2, release.set).start()
        t0 = time.monotonic()
        assert server.drain(TIMEOUT)
        assert time.monotonic() - t0 >= 0.15  # it did wait
        assert c.answer() == Replies([reply("1")])  # and the answer was sent
    finally:
        c.close()


def test_drain_gives_up_after_its_timeout(serve, host):
    server = serve()
    release, started = threading.Event(), threading.Event()
    slow_host(host, release, started)
    c = Client(server.path)
    try:
        c.send(encode_command(Request(locale())))
        assert started.wait(TIMEOUT)
        assert server.drain(0.1) is False
    finally:
        release.set()
        c.close()


def test_drain_with_nothing_in_progress_returns_at_once(serve, host):
    server = serve()
    c = Client(server.path)
    try:
        assert c.ask(Status()) == StateAnswer(NO_STATE)  # answered and done
        t0 = time.monotonic()
        assert server.drain(TIMEOUT)
        assert time.monotonic() - t0 < 0.5
    finally:
        c.close()


def test_subscribers_are_not_waited_for(serve, host):
    server = serve()
    c = Client(server.path)
    try:
        c.send(encode_command(Subscribe()))
        c.answer()
        assert wait_for(lambda: host.subscribers)
        assert server.drain(0.5)
    finally:
        c.close()


# --- closing when nobody uses it ------------------------------------------------------------


def test_a_visit_between_two_looks_counts(serve):
    server = serve()
    assert not server.take_used()
    c = Client(server.path)
    c.ask(Status())
    c.close()
    assert wait_for(lambda: not handler_threads())
    assert server.take_used()
    assert not server.take_used()


def test_a_connected_client_keeps_it_open(serve):
    server = serve()
    c = Client(server.path)
    c.ask(Status())
    server.take_used()
    assert server.take_used()  # still there
    assert not server.close_if_unused()
    assert isinstance(c.ask(Status()), StateAnswer)
    c.close()


def test_once_closed_nobody_gets_in(serve):
    server = serve()
    assert server.close_if_unused()
    c = Client(server.path)
    with pytest.raises((AssertionError, OSError)):
        c.ask(Status())
    c.close()
