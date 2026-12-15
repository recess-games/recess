"""The store's feed of Android's state: states reach the GUI thread,
an unreachable daemon is reported as nothing running and tried again, and stop() ends it.
The daemon client is a fake; the Qt event loop is real."""

import itertools
import threading
import time

import pytest
from PySide6.QtCore import QCoreApplication

from recess.host.client import DaemonError
from recess.host.pcs_host import AndroidState, Session
from recess.store import android
from recess.store.android import UNKNOWN, AndroidFeed

TIMEOUT = 5


def state(n: int) -> AndroidState:
    return AndroidState(True, None, None, session=Session.RUNNING, boot=n)


class FakeClient:
    """subscribe() yields `states`, then fails with `end`, or waits for interrupt()."""

    def __init__(self, states, end: Exception | None = None):
        self.states = states
        self.end = end
        self.interrupted = threading.Event()
        self.closed = False

    def subscribe(self):
        yield from self.states
        if self.end is not None:
            raise self.end
        self.interrupted.wait()
        raise DaemonError("the daemon closed the connection")

    def interrupt(self):
        self.interrupted.set()

    def close(self):
        self.closed = True


class Connect:
    """client.connect: hands out the scripted clients (or raises), then waits forever."""

    def __init__(self, *outcomes):
        self.outcomes = list(outcomes)
        self.calls = 0
        self.clients: list[FakeClient] = []

    def __call__(self):
        self.calls += 1
        if not self.outcomes:
            client = FakeClient([])
        else:
            outcome = self.outcomes.pop(0)
            if isinstance(outcome, Exception):
                raise outcome
            client = outcome
        self.clients.append(client)
        return client


class Seen:
    def __init__(self):
        self.states: list[AndroidState] = []
        self.threads: list[threading.Thread] = []

    def __call__(self, s: AndroidState) -> None:
        self.states.append(s)
        self.threads.append(threading.current_thread())


def pump_until(predicate) -> bool:
    """Run Qt's event loop (queued deliveries) until `predicate()`."""
    deadline = time.monotonic() + TIMEOUT
    while time.monotonic() < deadline:
        QCoreApplication.processEvents()
        if predicate():
            return True
        time.sleep(0.01)
    return False


@pytest.fixture(autouse=True)
def quick_retries(monkeypatch):
    monkeypatch.setattr(android, "RETRY_MIN", 0.05)
    monkeypatch.setattr(android, "RETRY_MAX", 0.2)


@pytest.fixture
def feed_of(qapp):
    made: list[AndroidFeed] = []

    def make(connect):
        seen = Seen()
        feed = AndroidFeed(seen, connect=connect)
        made.append(feed)
        feed.start()
        return feed, seen

    yield make
    for feed in made:
        feed.stop()


def test_states_reach_the_gui_thread_in_order(feed_of):
    _feed, seen = feed_of(Connect(FakeClient([state(1), state(2), state(3)])))
    assert pump_until(lambda: len(seen.states) == 3)
    assert seen.states == [state(1), state(2), state(3)]
    assert all(t is threading.main_thread() for t in seen.threads)


def test_an_unreachable_daemon_is_nothing_running_and_tried_again(feed_of):
    connect = Connect(DaemonError("the PCS daemon didn't start"), FakeClient([state(1)]))
    _feed, seen = feed_of(connect)
    assert pump_until(lambda: state(1) in seen.states)
    assert seen.states == [UNKNOWN, state(1)]
    assert connect.calls == 2


def test_a_daemon_that_goes_away_is_nothing_running_then_reconnected(feed_of):
    gone = FakeClient([state(1)], end=DaemonError("the daemon closed the connection"))
    connect = Connect(gone, FakeClient([state(2)]))
    _feed, seen = feed_of(connect)
    assert pump_until(lambda: state(2) in seen.states)
    assert seen.states == [state(1), UNKNOWN, state(2)]
    assert gone.closed


def test_retries_back_off(feed_of, monkeypatch):
    monkeypatch.setattr(android, "RETRY_MIN", 0.02)
    monkeypatch.setattr(android, "RETRY_MAX", 0.08)
    times: list[float] = []

    def failing():
        times.append(time.monotonic())
        raise DaemonError("no")

    feed, _seen = feed_of(failing)
    assert pump_until(lambda: len(times) >= 5)
    feed.stop()
    gaps = [b - a for a, b in itertools.pairwise(times)]
    assert gaps[0] < gaps[2]  # 0.02, 0.04, 0.08...
    assert max(gaps) < 0.5  # ...up to the ceiling


def test_stop_ends_a_waiting_subscription_and_delivers_nothing_more(feed_of):
    connect = Connect(FakeClient([state(1)]))
    feed, seen = feed_of(connect)
    assert pump_until(lambda: seen.states)
    feed.stop()
    assert feed._thread is not None and not feed._thread.is_alive()
    assert connect.clients[0].interrupted.is_set() and connect.clients[0].closed
    QCoreApplication.processEvents()
    assert seen.states == [state(1)]  # no UNKNOWN after stopping
