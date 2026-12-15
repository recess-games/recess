"""The client of our service in Android, against a real TCP server that plays its part. The
messages are the ones HostLink.java (recess-games/android-image) reads and writes."""

import json
import socket
import threading

import pytest

from recess.android import agent as agent_module
from recess.android.agent import Agent, AgentError, Game

STATE = {
    "booted": True,
    "pcs_ready": True,
    "native_bridge": "libndk_translation.so",
    "abis": "x86_64,arm64-v8a,x86",
    "apps": [
        {"package": "com.rovio.baba", "version_code": 26080100, "installed_ms": 1797183481077},
        {"package": "com.ludo.king", "version_code": 425, "installed_ms": 1797088503000},
    ],
    "running": ["com.rovio.baba", "com.ludo.king"],
}


class Server:
    """Answers each connection's one request with `lines`, then closes it."""

    def __init__(self):
        self.lines: list[bytes] = []
        self.requests: list[dict] = []
        self.closed = threading.Event()  # a connection has ended
        self.hold = False  # keep the connection open after the lines, until the client goes
        self.sock = socket.create_server(("127.0.0.1", 0))
        self.port = self.sock.getsockname()[1]
        threading.Thread(target=self._serve, daemon=True).start()

    def _serve(self):
        while True:
            try:
                conn, _ = self.sock.accept()
            except OSError:
                return
            with conn, conn.makefile("rb") as f:
                self.requests.append(json.loads(f.readline()))
                for line in self.lines:
                    conn.sendall(line)
                if self.hold:
                    f.readline()
            self.closed.set()

    def close(self):
        # shutdown() too: accept(), on the other thread, would keep the port open.
        self.sock.shutdown(socket.SHUT_RDWR)
        self.sock.close()

    def answer(self, *messages):
        self.lines = [json.dumps(m).encode() + b"\n" for m in messages]


@pytest.fixture
def server():
    s = Server()
    yield s
    if s.sock.fileno() != -1:
        s.close()


@pytest.fixture
def agent(server):
    return Agent("127.0.0.1", server.port)


def test_the_port_is_the_images():
    """HostLink.PORT: changing one needs the other, and a new image version."""
    assert agent_module.PORT == 50052


def test_watch_gives_the_state_each_time_it_comes(server, agent):
    server.answer(STATE, {**STATE, "running": []})
    states = agent.watch()
    first = next(states)
    assert first.booted and first.pcs_ready
    assert (first.native_bridge, first.abis) == ("libndk_translation.so", "x86_64,arm64-v8a,x86")
    assert first.games == (  # by package
        Game("com.ludo.king", 425, 1797088503000),
        Game("com.rovio.baba", 26080100, 1797183481077),
    )
    assert first.running == ("com.ludo.king", "com.rovio.baba")
    assert next(states).running == ()
    with pytest.raises(AgentError, match="closed the connection"):
        next(states)
    assert server.requests == [{"cmd": "watch"}]


def test_a_silent_watch_ends(server, agent, monkeypatch):
    """The state is repeated, so silence means Android is gone (or frozen)."""
    monkeypatch.setattr(agent_module, "WATCH_TIMEOUT", 0.1)
    server.hold = True
    with pytest.raises(AgentError, match="timed out"):
        next(agent.watch())


@pytest.mark.parametrize("booted", [True, False])
def test_booted_takes_one_look_and_hangs_up(server, agent, booted):
    server.answer({**STATE, "booted": booted})
    server.hold = True
    assert agent.booted() is booted
    assert server.closed.wait(5)


def test_an_unreachable_android_isnt_booted(server, agent):
    server.close()
    assert agent.booted() is False


@pytest.mark.parametrize(
    "call, request_",
    [
        (lambda a: a.stop("a.b"), {"cmd": "stop", "package": "a.b"}),
        (lambda a: a.restart_pcs(), {"cmd": "restart_pcs"}),
        (
            lambda a: a.prepare_launch("a.b", windowed=True),
            {"cmd": "prepare_launch", "package": "a.b", "windowed": True},
        ),
    ],
    ids=["stop", "restart_pcs", "prepare_launch"],
)
def test_requests(server, agent, call, request_):
    server.answer({"ok": True})
    call(agent)
    assert server.requests == [request_]


@pytest.mark.parametrize("running", [True, False])
def test_running(server, agent, running):
    server.answer({"ok": True, "running": running})
    assert agent.running("a.b") is running
    assert server.requests == [{"cmd": "running", "package": "a.b"}]


def test_a_refusal_says_why(server, agent):
    server.answer({"ok": False, "error": "a.b came with the image"})
    with pytest.raises(AgentError, match="stop: a.b came with the image"):
        agent.stop("a.b")


def test_nobody_listening_is_an_agent_error(server, agent):
    server.close()
    with pytest.raises(AgentError, match="can't reach Recess's service in Android"):
        agent.stop("a.b")


@pytest.mark.parametrize("line", [b"", b"not json\n", b"[]\n", b"\xff\n", b'{"ok": true}'])
def test_a_broken_answer_is_an_agent_error(server, agent, line):
    server.lines = [line]
    with pytest.raises(AgentError):
        agent.stop("a.b")


@pytest.mark.parametrize("state", [{}, {**STATE, "apps": [{}]}, {**STATE, "running": None}])
def test_a_broken_state_is_an_agent_error(server, agent, state):
    server.answer(state)
    with pytest.raises(AgentError, match="not Android's state"):
        next(agent.watch())
