"""Stopping Android once nothing uses it: the rule, the daemon's doors, and the keeper."""

import threading

import pytest

from recess.__main__ import main
from recess.core import state
from recess.host import daemon
from recess.host.daemon import Android, IdleStop
from recess.host.pcs_host import AndroidState
from recess.proto.defs.play.games.battlestar.service.v1.proto import ipc_pb2

DELAY = 5 * 60


class World:
    """A host, its clients and a clock, all still."""

    def __init__(self):
        self.now = 1000.0
        self.android = AndroidState(connected=True, user=None, pcs=None, running=())
        self.client = False
        self.can_close = True
        self.closed = 0

    def state(self):
        return self.android

    def clients(self):
        return self.client

    def close(self):
        self.closed += self.can_close
        return self.can_close

    def installs(self, *statuses):
        user = ipc_pb2.AndroidUserState()
        for status in statuses:
            s = user.android_install_sessions.install_sessions.add(package_name="a")
            getattr(s, status).SetInParent()
        self.android = AndroidState(connected=True, user=user, pcs=None, running=())


@pytest.fixture
def world(monkeypatch, tmp_path):
    monkeypatch.setenv("XDG_DATA_HOME", str(tmp_path))
    return World()


@pytest.fixture
def idle(world):
    return IdleStop(world, world.clients, world.close, lambda: world.now)


def test_due_after_the_delay(world, idle):
    world.now += DELAY - 1
    assert not idle.due()
    world.now += 1
    assert idle.due()
    assert world.closed == 1


def test_a_client_starts_the_wait_again(world, idle):
    world.now += DELAY
    world.client = True
    assert not idle.due()
    world.client = False
    world.now += DELAY - 1
    assert not idle.due()
    world.now += 1
    assert idle.due()


def test_a_running_game_keeps_android(world, idle):
    world.android = AndroidState(connected=True, user=None, pcs=None, running=("com.a",))
    world.now += DELAY * 10
    assert not idle.due()


@pytest.mark.parametrize("status", ["pending", "downloading", "installing", "canceling"])
def test_an_install_keeps_android(world, idle, status):
    world.installs("finished", status)
    world.now += DELAY
    assert not idle.due()


def test_a_finished_install_doesnt(world, idle):
    world.installs("finished")
    world.now += DELAY
    assert idle.due()


def test_a_client_at_the_last_moment_wins(world, idle):
    world.can_close = False
    world.now += DELAY
    assert not idle.due()


def test_zero_means_never(world, idle):
    state.set_idle_stop(0)
    world.now += DELAY * 100
    assert not idle.due()


def test_a_new_delay_counts_at_once(world, idle):
    world.now += 61
    assert not idle.due()
    state.set_idle_stop(1)
    assert idle.due()


def test_a_corrupt_state_means_the_default(world, idle):
    state.default_path().parent.mkdir(parents=True, exist_ok=True)
    state.default_path().write_text("{")
    world.now += DELAY - 1
    assert not idle.due()
    world.now += 1
    assert idle.due()


def test_the_keeper_stops_the_daemon(monkeypatch):
    stops = []
    keeper = Android(None, stops.append, idle=lambda: True)  # type: ignore[arg-type]
    monkeypatch.setattr(keeper, "bring_up", lambda: True)
    monkeypatch.setattr(keeper, "check", lambda: True)
    monkeypatch.setattr(daemon, "CHECK_INTERVAL", 0.01)
    keeper._host = type("H", (), {"connected": True})()  # type: ignore[assignment]
    keeper.run(threading.Event())
    assert keeper.idle
    assert stops == ["nothing has used Android for a while"]


def test_the_command_shows_and_sets_the_delay(world, capsys):
    assert main(["android", "idle-stop"]) == 0
    assert "after 5 min" in capsys.readouterr().out
    assert main(["android", "idle-stop", "0"]) == 0
    assert "keeps running" in capsys.readouterr().out
    assert state.load().idle_stop_minutes == 0
    assert main(["android", "idle-stop", "-1"]) != 0
    assert state.load().idle_stop_minutes == 0
