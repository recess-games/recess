"""The daemon process: main() run in a subprocess, end to end with a real
PcsHost. A small runner points it at 127.0.0.1 and free ports instead of Waydroid's bridge, and
fakes Waydroid's status; a fake PCS connects there."""

import os
import shutil
import signal
import socket
import subprocess
import sys
import tempfile
import time
from pathlib import Path

import pytest

from recess.core import state
from recess.host import pcs
from recess.host.control import (
    Failure,
    Request,
    StateAnswer,
    Status,
    decode_answer,
    encode_command,
)
from recess.host.daemon import AlreadyRunning, hold_lock
from recess.host.pcs_host import Session
from recess.proto.defs.play.games.battlestar.service.v1.proto import ipc_pb2
from tests.support import FakePcs, free_port, wait_for

TIMEOUT = 10
DEVICE_ID = 0xF123456789ABCDEF

# Runs daemon.main() with PCS's address and ports replaced, and Waydroid faked. argv: recv port,
# send port, then "nobridge" (the bridge never appears) or "-" (127.0.0.1). Waydroid's status is
# read from $XDG_RUNTIME_DIR/waydroid-status at every call (default RUNNING), so a test can stop
# the session; Android never reports itself booted, so PCS is never restarted, and its
# service is never reached. XDG_CONFIG_HOME is empty: not signed in, so the account adder never calls Google.
RUNNER = """
import os, sys, time
from pathlib import Path
from recess import constants
from recess.android import waydroid
from recess.android.agent import Agent, AgentError
from recess.host import daemon, pcs

recv, send, bridge = sys.argv[1:4]
constants.PCS_RECV_PORT, constants.PCS_SEND_PORT = int(recv), int(send)
daemon.SESSION_TIMEOUT, daemon.CHECK_INTERVAL, daemon.FAILED_LINGER = 0.5, 0.1, 1.0

def no_bridge(interface=pcs.BRIDGE):
    raise OSError(19, "No such device")

pcs.bridge_address = no_bridge if bridge == "nobridge" else (lambda interface=pcs.BRIDGE: "127.0.0.1")

status_file = Path(os.environ["XDG_RUNTIME_DIR"]) / "waydroid-status"

def status():
    session = status_file.read_text().strip() if status_file.exists() else "RUNNING"
    ip = "127.0.0.1" if session == "RUNNING" else None
    return waydroid.Status(session, session, ip, True)

def unreachable(self):
    raise AgentError("can't reach Android")

def stop_session():  # never the real one
    print("stop_session", flush=True)
    time.sleep(float(os.environ.get("STOP_TAKES", "0")))
    status_file.write_text("STOPPED")

def start_session(log_path):
    status_file.write_text("RUNNING")

waydroid.status = status
waydroid.stop_session, waydroid.start_session = stop_session, start_session
waydroid.network_settled = lambda *a, **k: True  # the host's real network isn't the test's
Agent._connect = unreachable
sys.exit(daemon.main(["-v"]))
"""


class Daemon:
    def __init__(self, runtime: Path, ports: tuple[int, int], bridge: str = "-"):
        self.log = runtime / f"daemon-{time.monotonic_ns()}.log"
        env = {
            **os.environ,
            "XDG_RUNTIME_DIR": str(runtime),
            "XDG_CONFIG_HOME": str(runtime / "config"),
            "XDG_DATA_HOME": str(runtime / "data"),
            "PYTHONUNBUFFERED": "1",
        }
        with open(self.log, "wb") as log:
            self.proc = subprocess.Popen(
                [sys.executable, "-c", RUNNER, str(ports[0]), str(ports[1]), bridge],
                env=env,
                stdout=log,
                stderr=subprocess.STDOUT,
            )

    def output(self) -> str:
        return self.log.read_text()

    def wait(self) -> int:
        return self.proc.wait(TIMEOUT)

    def stop(self, sig: int = signal.SIGTERM) -> int:
        self.proc.send_signal(sig)
        return self.wait()


class Client:
    def __init__(self, path: Path):
        self.sock = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
        self.sock.settimeout(TIMEOUT)
        self.sock.connect(str(path))
        self.lines = self.sock.makefile("rb")

    def ask(self, command):
        self.sock.sendall(encode_command(command))
        return self.answer()

    def answer(self):
        line = self.lines.readline()
        assert line, "the daemon closed the connection"
        return decode_answer(line)

    def close(self):
        self.lines.close()
        self.sock.close()


def connects(path: Path) -> bool:
    try:
        Client(path).close()
        return True
    except OSError:
        return False


def port_free(port: int) -> bool:
    with socket.socket() as s:
        s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        try:
            s.bind(("127.0.0.1", port))
            return True
        except OSError:
            return False


@pytest.fixture
def runtime():
    """XDG_RUNTIME_DIR for the daemon: short, since Unix socket paths are limited."""
    path = Path(tempfile.mkdtemp(prefix="pg-"))
    yield path
    shutil.rmtree(path, ignore_errors=True)


@pytest.fixture
def sock(runtime) -> Path:
    return runtime / "recess" / "pcs.sock"


@pytest.fixture
def ports():
    return free_port(), free_port()


@pytest.fixture
def start(runtime, ports):
    """start() runs a daemon; any still running afterwards is killed."""
    started: list[Daemon] = []

    def run(bridge: str = "-") -> Daemon:
        d = Daemon(runtime, ports, bridge)
        started.append(d)
        return d

    yield run
    for d in started:
        if d.proc.poll() is None:
            d.proc.kill()
            d.proc.wait()


def session_running(sock: Path) -> bool:
    try:
        c = Client(sock)
    except OSError:
        return False
    try:
        return c.ask(Status()).state.session is Session.RUNNING
    finally:
        c.close()


@pytest.fixture
def running(start, sock) -> Daemon:
    """A daemon listening for PCS: the control socket comes first, PCS's ports once the
    (faked) session is up, and the session reads RUNNING only after they're bound."""
    d = start()
    assert wait_for(lambda: session_running(sock)), d.output()
    return d


def test_it_serves_status_before_pcs_connects(running, sock):
    c = Client(sock)
    try:
        answer = c.ask(Status())
        assert isinstance(answer, StateAnswer)
        assert not answer.state.connected
    finally:
        c.close()


def test_pcs_state_reaches_clients_end_to_end(running, sock, ports):
    fake = FakePcs(*ports)
    c = Client(sock)
    try:
        user = ipc_pb2.AndroidUserState()
        user.user_id.SetInParent()
        user.phonesky_readiness_state.device_id = DEVICE_ID
        d = ipc_pb2.Datagram(request_id="PCS-1")
        d.user_state.CopyFrom(user)
        fake.writes.sendall(pcs.frame(d))
        assert wait_for(lambda: c.ask(Status()).state.device_id == str(DEVICE_ID))
        assert c.ask(Status()).state.connected
    finally:
        c.close()
        fake.close()


def test_a_request_reaches_pcs_and_its_reply_comes_back(running, sock, ports):
    fake = FakePcs(*ports)
    c = Client(sock)
    try:
        assert wait_for(lambda: c.ask(Status()).state.connected)
        request = ipc_pb2.Datagram()
        request.set_locale_request.language = "en"
        c.sock.sendall(encode_command(Request(request, timeout=5)))
        sent = ipc_pb2.Datagram.FromString(pcs.read_frame(fake.reads))
        assert sent.set_locale_request.language == "en"
        reply = ipc_pb2.Datagram(response_to=sent.request_id, terminal_response=True)
        reply.empty_response.SetInParent()
        fake.writes.sendall(pcs.frame(reply))
        assert c.answer().replies == [reply]
    finally:
        c.close()
        fake.close()


def test_the_socket_is_in_the_runtime_dir_and_private(running, sock):
    assert sock.exists()
    assert os.stat(sock).st_mode & 0o077 == 0
    assert os.stat(sock.parent).st_mode & 0o777 == 0o700


def test_a_second_daemon_exits_quietly_and_the_first_serves_on(running, start, sock):
    second = start()
    assert second.wait() == 0
    assert "another daemon is running" in second.output()
    assert "Traceback" not in second.output()
    c = Client(sock)
    try:
        assert isinstance(c.ask(Status()), StateAnswer)
    finally:
        c.close()
    assert running.proc.poll() is None


@pytest.mark.parametrize("sig", [signal.SIGTERM, signal.SIGINT], ids=["SIGTERM", "SIGINT"])
def test_a_stop_signal_cleans_up(running, sock, ports, sig):
    assert running.stop(sig) == 0
    out = running.output()
    assert f"stopping ({signal.Signals(sig).name})" in out
    assert "Traceback" not in out
    assert not sock.exists()
    os.close(hold_lock(sock.with_suffix(".lock")))  # the lock is free
    assert all(port_free(p) for p in ports)  # and PCS's ports


def test_stopping_with_pcs_connected_is_clean(running, sock, ports):
    fake = FakePcs(*ports)
    c = Client(sock)
    try:
        assert wait_for(lambda: c.ask(Status()).state.connected)
    finally:
        c.close()
    assert running.stop() == 0
    assert fake.reads.recv(1) == b""  # PCS's connections were closed
    fake.close()
    assert "Traceback" not in running.output()


def test_a_request_waiting_when_stopped_is_told(running, sock, ports):
    """Shutdown closes PCS's side after the control socket: a waiting client gets an answer."""
    fake = FakePcs(*ports)
    c = Client(sock)
    try:
        assert wait_for(lambda: c.ask(Status()).state.connected)
        request = ipc_pb2.Datagram()
        request.set_locale_request.SetInParent()
        c.sock.sendall(encode_command(Request(request, timeout=30)))
        pcs.read_frame(fake.reads)  # it reached PCS, which never replies
        running.proc.send_signal(signal.SIGTERM)
        answer = c.answer()
        assert isinstance(answer, Failure) and answer.kind == "Disconnected"
        assert running.wait() == 0
    finally:
        c.close()
        fake.close()


def test_a_session_that_wont_come_up_is_reported_then_the_daemon_exits(start, sock):
    """The control socket comes up first, so the client that started the daemon can read why
    Android didn't; then the daemon goes, and the next command tries again."""
    d = start("nobridge")
    assert wait_for(lambda: connects(sock)), d.output()
    c = Client(sock)
    try:
        assert wait_for(lambda: c.ask(Status()).state.session is Session.FAILED)
        state = c.ask(Status()).state
        assert "didn't come up" in state.error
        assert not state.connected
    finally:
        c.close()
    assert d.wait() == 1
    assert not sock.exists()
    os.close(hold_lock(sock.with_suffix(".lock")))  # released on the way out


def test_the_first_answer_already_says_starting(start, sock):
    """Never "stopped" while the keeper is getting going: a waiting client would give up."""
    d = start("nobridge")
    assert wait_for(lambda: connects(sock)), d.output()
    c = Client(sock)
    try:
        assert c.ask(Status()).state.session in (Session.STARTING, Session.FAILED)
    finally:
        c.close()


def test_the_session_comes_up_as_running(running, sock):
    c = Client(sock)
    try:
        assert wait_for(lambda: c.ask(Status()).state.session is Session.RUNNING)
    finally:
        c.close()


def test_the_daemon_exits_when_the_session_stops(running, runtime, sock, ports):
    c = Client(sock)
    try:
        assert wait_for(lambda: c.ask(Status()).state.session is Session.RUNNING)
    finally:
        c.close()
    (runtime / "waydroid-status").write_text("STOPPED")
    assert running.wait() == 0
    out = running.output()
    assert "the Waydroid session stopped: stopping" in out
    assert "Traceback" not in out
    assert not sock.exists()
    assert all(port_free(p) for p in ports)


def test_a_killed_daemon_leaves_nothing_in_the_way(running, start, sock):
    """SIGKILL: no cleanup runs. The kernel frees the lock; the next daemon replaces the
    socket file left behind."""
    running.proc.kill()
    running.proc.wait()
    assert sock.exists()  # left behind
    with pytest.raises(OSError):
        Client(sock)  # and dead
    again = start()
    assert wait_for(lambda: connects(sock)), again.output()
    c = Client(sock)
    try:
        assert isinstance(c.ask(Status()), StateAnswer)
    finally:
        c.close()


def test_held_lock_is_what_stops_a_daemon(start, sock):
    """Even with no socket at all, a held lock means "another daemon is running"."""
    fd = hold_lock(sock.with_suffix(".lock"))
    try:
        d = start()
        assert d.wait() == 0
        assert "another daemon is running" in d.output()
        assert not sock.exists()
    finally:
        os.close(fd)


def test_already_running_is_an_exception():
    assert issubclass(AlreadyRunning, Exception)


def test_an_unused_android_is_stopped(start, runtime, sock):
    state.set_idle_stop(0.5 / 60, runtime / "data" / "recess" / "state.json")
    d = start()
    assert d.wait() == 0
    assert "nothing has used Android" in d.output()
    assert "stop_session" in d.output()
    assert not sock.exists()


def test_a_client_keeps_android_until_it_leaves(start, runtime, sock):
    state.set_idle_stop(0.5 / 60, runtime / "data" / "recess" / "state.json")
    d = start()
    assert wait_for(lambda: session_running(sock)), d.output()
    c = Client(sock)
    c.ask(Status())
    time.sleep(1.5)
    assert d.proc.poll() is None
    c.close()
    assert d.wait() == 0


def test_stopping_the_daemon_by_hand_leaves_android(running):
    assert running.stop() == 0
    assert "stop_session" not in running.output()
