"""Following Android's state through our service in it. The service is a fake."""

import logging
import threading

import pytest

from recess.android.agent import AgentError, AgentState, Game
from recess.host import apps
from recess.host.apps import AndroidWatcher
from recess.host.pcs_host import InstalledApp, PcsHost, Session

BOOTING = AgentState(False, False, "libndk_translation.so", "x86_64,arm64-v8a,x86", (), ())
LUDO = Game("com.ludo.king", 425, 1797088503000)
PLAYING = AgentState(
    True, True, "libndk_translation.so", "x86_64,arm64-v8a,x86", (LUDO,), ("com.ludo.king",)
)


class FakeAgent:
    """Each watch() gives the next list of states, then fails as a lost connection does."""

    def __init__(self, *connections):
        self.connections = list(connections)
        self.watches = 0

    def watch(self):
        self.watches += 1
        yield from self.connections.pop(0) if self.connections else ()
        raise AgentError("gone")


@pytest.fixture
def host():
    h = PcsHost()
    h.set_session(Session.RUNNING)
    return h


def follow(host, agent):
    AndroidWatcher(host, lambda: agent).follow(threading.Event())


def test_the_state_reaches_the_host(host):
    follow(host, FakeAgent([PLAYING]))
    state = host.state()
    assert state.apps == (InstalledApp("com.ludo.king", 425, 1797088503000),)
    assert state.running == ("com.ludo.king",)
    assert state.arm_translation is True
    assert state.boot == 94


def test_every_change_reaches_the_host(host):
    seen = []
    host.subscribe(lambda s: seen.append((s.boot, s.running)))
    follow(host, FakeAgent([BOOTING, PLAYING]))
    assert seen[0] == (90, None)
    assert seen[-1] == (94, ("com.ludo.king",))


def test_no_translation_is_reported_as_such(host):
    follow(host, FakeAgent([AgentState(True, True, "0", "x86_64,x86", (), ())]))
    assert host.state().arm_translation is False


def test_an_unknown_abi_list_decides_nothing(host):
    follow(host, FakeAgent([AgentState(True, True, "", "", (), ())]))
    assert host.state().arm_translation is None


def test_a_lost_connection_keeps_the_last_state(host):
    follow(host, FakeAgent([PLAYING]))
    follow(host, FakeAgent())
    assert host.state().running == ("com.ludo.king",)


@pytest.mark.parametrize("session", [Session.STARTING, Session.STOPPED, Session.FAILED])
def test_android_isnt_asked_unless_the_session_runs(host, session):
    host.set_session(session)
    agent = FakeAgent([PLAYING])
    follow(host, agent)
    assert agent.watches == 0


def test_without_an_address_nothing_happens(host):
    follow(host, None)
    assert host.state().apps is None


def test_an_android_that_doesnt_answer_is_worth_one_warning_once_pcs_is_there(
    host, monkeypatch, caplog
):
    """An image from before our service: PCS works, and no games would ever show."""
    caplog.set_level(logging.WARNING)
    watcher = AndroidWatcher(host, lambda: FakeAgent())  # type: ignore[arg-type,return-value]
    watcher.follow(threading.Event())
    assert caplog.messages == []  # still booting, as far as we know
    monkeypatch.setattr(PcsHost, "connected", property(lambda self: True))
    watcher.follow(threading.Event())
    watcher.follow(threading.Event())
    assert len(caplog.messages) == 1 and "up to date" in caplog.messages[0]


def test_run_connects_again_until_stopped(host, monkeypatch):
    monkeypatch.setattr(apps, "RETRY_INTERVAL", 0.01)
    stop = threading.Event()
    agent = FakeAgent([BOOTING], [PLAYING])
    host.subscribe(lambda s: stop.set() if s.running else None)
    thread = threading.Thread(target=AndroidWatcher(host, lambda: agent).run, args=(stop,))  # type: ignore[arg-type,return-value]
    thread.start()
    thread.join(5)
    assert not thread.is_alive()
    assert agent.watches == 2
