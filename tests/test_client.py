"""The daemon client: the protocol as method calls, failures as the
exceptions they were in the daemon, and connect() starting a daemon on demand. Protocol tests
use an in-process server with a fake host; start-on-demand tests run real daemon processes
(the runner from test_daemon_main, so Waydroid is faked)."""

import os
import shutil
import socket
import subprocess
import sys
import tempfile
import threading
import time
from pathlib import Path

import pytest

from recess.core import state
from recess.host import client, daemon
from recess.host.client import DaemonError
from recess.host.control import socket_path
from recess.host.daemon import ControlServer
from recess.host.pcs import Disconnected
from recess.host.pcs_host import AndroidState, Session, UnknownMessage
from recess.proto.defs.play.games.battlestar.service.v1.proto import ipc_pb2
from tests.support import free_port, wait_for
from tests.test_daemon import NO_STATE, FakeHost, handler_threads, locale, reply, state_with
from tests.test_daemon_main import RUNNER

TIMEOUT = 10


@pytest.fixture
def runtime(monkeypatch, tmp_path):
    """A short XDG_RUNTIME_DIR (socket paths are limited) and a private cache, for this test."""
    path = Path(tempfile.mkdtemp(prefix="pg-"))
    monkeypatch.setenv("XDG_RUNTIME_DIR", str(path))
    monkeypatch.setenv("XDG_CACHE_HOME", str(tmp_path / "cache"))
    monkeypatch.setenv("XDG_DATA_HOME", str(tmp_path / "data"))
    yield path
    shutil.rmtree(path, ignore_errors=True)


@pytest.fixture
def host():
    return FakeHost()


@pytest.fixture
def server(runtime, host, monkeypatch):
    """An in-process daemon socket; its client threads end with the test."""
    monkeypatch.setattr(daemon, "IDLE_CHECK", 0.05)  # subscribers notice a closed client
    path = socket_path()
    path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    made = ControlServer(host, path)
    thread = threading.Thread(target=made.serve_forever, daemon=True)
    thread.start()
    yield made
    made.shutdown()
    thread.join(TIMEOUT)
    assert wait_for(lambda: not handler_threads()), handler_threads()


@pytest.fixture
def c(server):
    with client.connect(start=False) as made:
        yield made


# --- commands -------------------------------------------------------------------------------


def test_status(c, host):
    host.current = state_with(42)
    assert c.status() == host.current
    assert c.status().device_id == "42"


def test_request(c, host):
    host.answer = [reply("1")]
    assert c.request(locale(), timeout=3) == [reply("1")]
    assert host.requests == [(locale(), 3.0)]


@pytest.mark.parametrize(
    "error, raised",
    [
        (Disconnected("PCS isn't connected"), Disconnected),
        (UnknownMessage("PCS doesn't understand request 1"), UnknownMessage),
        (TimeoutError("no reply from PCS"), TimeoutError),
    ],
)
def test_failures_are_the_exceptions_they_were_in_the_daemon(c, host, error, raised):
    host.answer = error
    with pytest.raises(raised, match=str(error)):
        c.request(locale())


def test_an_unknown_failure_kind_is_a_daemon_error(c, server):
    """A BadMessage answer: our own bug, not PCS's."""
    c._sock.sendall(b"not json\n")
    with pytest.raises(DaemonError, match="not JSON"):
        c._read()


def test_one_connection_serves_many_commands(c, host):
    for _ in range(3):
        assert c.status() == NO_STATE
        assert c.request(locale()) == [reply("1")]


# --- subscribe ------------------------------------------------------------------------------


def test_subscribe_yields_the_state_then_changes(c, host):
    host.current = state_with(1)
    states = c.subscribe()
    assert next(states) == state_with(1)
    assert wait_for(lambda: host.subscribers)
    host.change(state_with(2))
    assert next(states) == state_with(2)


def test_a_subscribed_connection_takes_no_commands(c, host):
    states = c.subscribe()
    next(states)
    with pytest.raises(DaemonError, match="subscribed: open another"):
        c.status()
    with pytest.raises(DaemonError, match="already subscribed"):
        next(c.subscribe())


def test_a_subscriber_waits_for_changes_however_long(c, host, monkeypatch):
    """After the first state, no timeout: changes come when they come."""
    monkeypatch.setattr(client, "STATUS_TIMEOUT", 0.1)
    states = c.subscribe()
    next(states)
    got = []
    t = threading.Thread(target=lambda: got.append(next(states)))
    t.start()
    time.sleep(0.4)  # well past the status timeout
    assert wait_for(lambda: host.subscribers)
    host.change(state_with(3))
    t.join(TIMEOUT)
    assert got == [state_with(3)]


def test_interrupt_ends_a_subscriber_waiting_for_changes(c, host):
    """From another thread, as the store's feed stops at exit."""
    states = c.subscribe()
    next(states)
    errors = []

    def wait_for_next():
        try:
            next(states)
        except DaemonError as e:
            errors.append(e)

    t = threading.Thread(target=wait_for_next)
    t.start()
    time.sleep(0.1)
    c.interrupt()
    t.join(TIMEOUT)
    assert not t.is_alive()
    assert len(errors) == 1


def test_interrupting_a_closed_client_is_harmless(c):
    c.close()
    c.interrupt()


# --- a daemon misbehaving -------------------------------------------------------------------


class RawDaemon:
    """A socket at the daemon's path that answers as told: `handle(conn)` per connection."""

    def __init__(self, handle):
        self.path = socket_path()
        self.path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
        self.sock = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
        self.sock.bind(str(self.path))
        self.sock.listen()
        self.conns: list[socket.socket] = []

        def serve():
            while True:
                try:
                    conn, _ = self.sock.accept()
                except OSError:
                    return
                self.conns.append(conn)
                handle(conn)

        self.thread = threading.Thread(target=serve, daemon=True)
        self.thread.start()

    def close(self):
        self.sock.shutdown(socket.SHUT_RDWR)  # close() alone doesn't wake accept()
        self.sock.close()
        self.thread.join(TIMEOUT)
        for conn in self.conns:
            conn.close()


@pytest.fixture
def raw(runtime):
    made = []

    def make(handle):
        d = RawDaemon(handle)
        made.append(d)
        return d

    yield make
    for d in made:
        d.close()


def test_a_daemon_that_never_answers(raw, monkeypatch):
    monkeypatch.setattr(client, "STATUS_TIMEOUT", 0.2)
    raw(lambda conn: None)
    with client.connect(start=False) as c, pytest.raises(DaemonError, match="didn't answer"):
        c.status()


def test_a_request_waits_its_timeout_plus_a_margin(raw, monkeypatch):
    monkeypatch.setattr(client, "REPLY_MARGIN", 0.2)
    raw(lambda conn: None)
    with client.connect(start=False) as c:
        t0 = time.monotonic()
        with pytest.raises(DaemonError, match="didn't answer"):
            c.request(locale(), timeout=0.3)
        assert 0.45 <= time.monotonic() - t0 < 3


def test_a_daemon_that_hangs_up(raw):
    raw(lambda conn: conn.close())
    with (
        client.connect(start=False) as c,
        pytest.raises(DaemonError, match="closed the connection|went away"),
    ):
        c.status()


def test_a_daemon_that_answers_nonsense(raw):
    raw(lambda conn: conn.sendall(b'{"ok": true}\n'))
    with (
        client.connect(start=False) as c,
        pytest.raises(DaemonError, match="bad answer from the daemon"),
    ):
        c.status()


def test_a_reply_where_state_was_expected(raw):
    raw(lambda conn: conn.sendall(b'{"ok": true, "replies": []}\n'))
    with (
        client.connect(start=False) as c,
        pytest.raises(DaemonError, match="unexpected answer to status"),
    ):
        c.status()


# --- connect and start on demand ------------------------------------------------------------


def test_without_a_daemon_and_not_starting_one(runtime):
    with pytest.raises(DaemonError, match="isn't running"):
        client.connect(start=False)


def test_a_dead_daemons_socket_file_counts_as_not_running(runtime):
    path = socket_path()
    path.parent.mkdir(mode=0o700, parents=True)
    stale = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
    stale.bind(str(path))
    stale.close()
    with pytest.raises(DaemonError, match="isn't running"):
        client.connect(start=False)


def test_a_running_daemon_is_reused(server, monkeypatch):
    monkeypatch.setattr(client, "_start_daemon", lambda log_path: pytest.fail("started one"))
    with client.connect() as c:
        assert c.status() == NO_STATE


def test_the_daemon_is_started_as_its_own_session(runtime, monkeypatch):
    seen = {}

    class Popen:
        def __init__(self, args, **kwargs):
            seen["args"], seen["kwargs"] = args, kwargs

    monkeypatch.setattr(client.subprocess, "Popen", Popen)
    client._start_daemon(Path("/x/daemon.log"))
    assert seen["args"] == [
        sys.executable, "-m", "recess.host.daemon", "-v", "--log", "/x/daemon.log",
    ]  # fmt: skip
    kwargs = seen["kwargs"]
    assert kwargs["start_new_session"] is True
    assert kwargs["stdin"] == kwargs["stdout"] == kwargs["stderr"] == subprocess.DEVNULL


def test_the_daemon_log_is_in_the_cache(runtime, tmp_path):
    assert client.daemon_log() == tmp_path / "cache" / "recess" / "daemon.log"


@pytest.fixture
def real_daemons(runtime, monkeypatch):
    """connect() starts the test runner (Waydroid faked) instead of the real daemon."""
    ports = (free_port(), free_port())
    started: list[subprocess.Popen] = []

    def start(log_path):
        proc = subprocess.Popen(
            [sys.executable, "-c", RUNNER, str(ports[0]), str(ports[1]), "-"],
            stdin=subprocess.DEVNULL,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        started.append(proc)
        return proc

    monkeypatch.setattr(client, "_start_daemon", start)
    yield started
    for proc in started:
        if proc.poll() is None:
            proc.terminate()
        proc.wait(TIMEOUT)


def test_connect_starts_a_daemon_when_none_runs(real_daemons):
    with client.connect() as c:
        state = c.status()
    assert isinstance(state, AndroidState)
    assert len(real_daemons) == 1
    with client.connect() as c:  # and the next command uses it
        c.status()
    assert len(real_daemons) == 1


def test_clients_racing_to_start_get_one_daemon(real_daemons):
    errors, states = [], []

    def go():
        try:
            with client.connect() as c:
                states.append(c.status())
        except Exception as e:  # noqa: BLE001 (reported below)
            errors.append(e)

    threads = [threading.Thread(target=go) for _ in range(4)]
    for t in threads:
        t.start()
    for t in threads:
        t.join(TIMEOUT * 2)
    assert errors == [] and len(states) == 4
    assert wait_for(lambda: sum(p.poll() is None for p in real_daemons) == 1)
    losers = [p.poll() for p in real_daemons if p.poll() is not None]
    assert all(code == 0 for code in losers)  # lost the race: exited quietly


def test_a_daemon_that_fails_to_start_says_why(runtime, monkeypatch):
    def start(log_path):
        log_path.parent.mkdir(parents=True, exist_ok=True)
        log_path.write_text("INFO starting\nERROR can't open the control socket: denied\n")
        return subprocess.Popen([sys.executable, "-c", "raise SystemExit(1)"])

    monkeypatch.setattr(client, "_start_daemon", start)
    with pytest.raises(DaemonError, match="didn't start: ERROR can't open the control socket"):
        client.connect()


def test_a_daemon_that_never_comes_up(runtime, monkeypatch):
    procs = []

    def start(log_path):
        procs.append(subprocess.Popen([sys.executable, "-c", "import time; time.sleep(30)"]))
        return procs[-1]

    monkeypatch.setattr(client, "_start_daemon", start)
    try:
        t0 = time.monotonic()
        with pytest.raises(DaemonError, match="didn't come up in 0.5 s"):
            client.connect(timeout=0.5)
        assert time.monotonic() - t0 < 3
    finally:
        for p in procs:
            p.kill()
            p.wait()


def test_a_failed_start_without_a_log(runtime, monkeypatch):
    monkeypatch.setattr(
        client,
        "_start_daemon",
        lambda log_path: subprocess.Popen([sys.executable, "-c", "raise SystemExit(1)"]),
    )
    with pytest.raises(DaemonError, match="didn't start: no log"):
        client.connect()


def test_the_session_phase_reaches_the_client(real_daemons):
    with client.connect() as c:
        assert wait_for(lambda: c.status().session is Session.RUNNING)


def test_close_by_context_manager(server):
    with client.connect(start=False) as c:
        c.status()
    with pytest.raises(OSError):
        c._sock.sendall(b"x")


def test_a_closed_client_reports_the_daemon_gone(server, monkeypatch):
    c = client.connect(start=False)
    server.shutdown()
    # the server's handler for this connection still answers: close our side instead
    c._sock.shutdown(socket.SHUT_RDWR)
    with pytest.raises(DaemonError):
        c.status()
    c.close()


def test_request_carries_the_datagram_unchanged(c, host):
    d = ipc_pb2.Datagram()
    d.set_locale_request.language = "pt"
    c.request(d)
    assert host.requests[0][0].set_locale_request.language == "pt"


def test_a_command_while_the_old_daemon_stops_android(runtime, real_daemons, monkeypatch):
    """The old one holds the lock until Android has stopped: the command waits it out, then
    gets a daemon of its own."""
    monkeypatch.setenv("STOP_TAKES", "1.5")
    state.set_idle_stop(0.5 / 60)
    with client.connect() as c:
        c.status()
    old = real_daemons[0]
    status = Path(os.environ["XDG_RUNTIME_DIR"]) / "recess" / "pcs.sock"
    assert wait_for(lambda: not status.exists())
    assert old.poll() is None  # stopping Android
    state.set_idle_stop(5)
    with client.connect() as c:
        assert isinstance(c.status(), AndroidState)
    assert old.poll() == 0
