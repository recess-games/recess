"""Android's state as PCS reports it: the latest AndroidUserState for user 0
and PlayClientServiceState, snapshots, subscribers, telemetry ignored, all cleared when PCS
leaves. A fake PCS on real local connections plays its side."""

import logging
import threading
import time

import pytest

from recess.host import pcs
from recess.host.pcs_host import AndroidState, PcsHost, Session
from recess.proto.defs.play.games.battlestar.service.v1.proto import ipc_pb2
from tests.support import FakePcs, wait_for

TIMEOUT = 5
DEVICE_ID = 0xF123456789ABCDEF  # above 2**63: must not come out negative


def user_state(
    device_id: int = DEVICE_ID, user: int = 0, email: str = ""
) -> ipc_pb2.AndroidUserState:
    s = ipc_pb2.AndroidUserState()
    s.user_id.SetInParent()
    if user:
        s.user_id.id = user
    if device_id:
        s.phonesky_readiness_state.device_id = device_id
    if email:
        s.android_accounts.accounts.add(account_email=email, auth_status="Ok")
    return s


def pcs_state(mode: int = 1) -> ipc_pb2.PlayClientServiceState:
    s = ipc_pb2.PlayClientServiceState()
    s.mode = mode
    return s


def telemetry() -> ipc_pb2.GuestLogEventsRequest:
    return ipc_pb2.GuestLogEventsRequest()


class Changes:
    """A subscriber that records every snapshot."""

    def __init__(self):
        self.items: list[AndroidState] = []
        self._cond = threading.Condition()

    def __call__(self, snapshot: AndroidState) -> None:
        with self._cond:
            self.items.append(snapshot)
            self._cond.notify_all()

    def wait(self, n: int) -> list[AndroidState]:
        with self._cond:
            assert self._cond.wait_for(lambda: len(self.items) >= n, TIMEOUT), self.items
            return self.items[:n]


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
def changes(host):
    made = Changes()
    host.subscribe(made)
    return made


# --- the snapshot ---------------------------------------------------------------------------


def test_before_pcs_there_is_no_state(host):
    state = host.state()
    assert state == AndroidState(connected=False, user=None, pcs=None)
    assert state.device_id is None


def test_connected_without_state_yet(host, fake):
    state = host.state()
    assert state.connected
    assert state.user is None and state.pcs is None


def test_user_state_is_kept(host, fake, changes):
    fake.send_body(user_state=user_state(email="a@b.c"))
    changes.wait(1)
    state = host.state()
    assert state.user == user_state(email="a@b.c")
    assert state.user.android_accounts.accounts[0].account_email == "a@b.c"


def test_pcs_state_is_kept(host, fake, changes):
    fake.send_body(pcs_state=pcs_state(mode=2))
    changes.wait(1)
    assert host.state().pcs == pcs_state(mode=2)


def test_the_latest_state_replaces_the_previous_one(host, fake, changes):
    fake.send_body(user_state=user_state(email="a@b.c"))
    fake.send_body(user_state=user_state(email="d@e.f"))
    changes.wait(2)
    accounts = host.state().user.android_accounts.accounts
    assert [a.account_email for a in accounts] == ["d@e.f"]


def test_both_states_are_kept_side_by_side(host, fake, changes):
    fake.send_body(pcs_state=pcs_state())
    fake.send_body(user_state=user_state())
    changes.wait(2)
    state = host.state()
    assert state.pcs == pcs_state() and state.user == user_state()


# --- the device id --------------------------------------------------------------------------


def test_device_id_is_decimal_and_unsigned(host, fake, changes):
    fake.send_body(user_state=user_state(DEVICE_ID))
    changes.wait(1)
    assert host.state().device_id == str(DEVICE_ID) == "17375808098319191535"


def test_device_id_is_none_until_the_play_store_has_one(host, fake, changes):
    fake.send_body(user_state=user_state(device_id=0))
    changes.wait(1)
    state = host.state()
    assert state.user is not None
    assert state.device_id is None


# --- other users and other messages ---------------------------------------------------------


def test_other_android_users_are_ignored(host, fake, changes):
    fake.send_body(user_state=user_state(user=10, email="other@b.c"))
    fake.send_body(pcs_state=pcs_state())  # a marker: arrives after the ignored one
    changes.wait(1)
    assert host.state().user is None
    assert len(changes.items) == 1


def test_telemetry_is_ignored_silently(host, fake, changes, caplog):
    caplog.set_level(logging.DEBUG, logger="recess.host.pcs_host")
    for _ in range(3):
        fake.send_body(guest_log_events_request=telemetry())
    fake.send_body(pcs_state=pcs_state())
    changes.wait(1)
    assert len(changes.items) == 1  # telemetry changed nothing
    assert "guest_log_events" not in caplog.text
    assert host.link.connected


def test_other_pcs_messages_change_nothing(host, fake, changes):
    fake.send_body(pcs_system_health_report=ipc_pb2.PcsSystemHealthReport())
    fake.send_body(pcs_state=pcs_state())
    changes.wait(1)
    assert len(changes.items) == 1
    assert host.state().user is None


# --- snapshots are copies -------------------------------------------------------------------


def test_snapshots_are_independent_of_the_held_state(host, fake, changes):
    fake.send_body(user_state=user_state(email="a@b.c"))
    changes.wait(1)
    snapshot = host.state()
    snapshot.user.android_accounts.accounts[0].account_email = "changed"
    assert host.state().user.android_accounts.accounts[0].account_email == "a@b.c"


def test_subscribers_get_their_own_copies(host, fake):
    def vandal(snapshot: AndroidState) -> None:
        if snapshot.user is not None:
            snapshot.user.phonesky_readiness_state.device_id = 1

    host.subscribe(vandal)
    after = Changes()
    host.subscribe(after)
    fake.send_body(user_state=user_state(DEVICE_ID))
    assert after.wait(1)[0].device_id == str(DEVICE_ID)
    assert host.state().device_id == str(DEVICE_ID)


def test_the_snapshot_is_frozen():
    state = AndroidState(connected=False, user=None, pcs=None)
    with pytest.raises(AttributeError):
        state.connected = True  # type: ignore[misc]


# --- subscribers ----------------------------------------------------------------------------


def test_subscribers_see_each_change_in_order(host, fake, changes):
    fake.send_body(pcs_state=pcs_state())
    fake.send_body(user_state=user_state(device_id=0))
    fake.send_body(user_state=user_state(DEVICE_ID))
    seen = changes.wait(3)
    assert [(s.pcs is not None, s.user is not None, s.device_id) for s in seen] == [
        (True, False, None),
        (True, True, None),
        (True, True, str(DEVICE_ID)),
    ]
    assert all(s.connected for s in seen)


def test_unsubscribe_stops_the_calls(host, fake, changes):
    other = Changes()
    unsubscribe = host.subscribe(other)
    fake.send_body(pcs_state=pcs_state())
    other.wait(1)
    unsubscribe()
    unsubscribe()  # twice is harmless
    fake.send_body(pcs_state=pcs_state(mode=2))
    changes.wait(2)
    assert len(other.items) == 1


def test_a_failing_subscriber_affects_nobody_else(host, fake, changes):
    def broken(snapshot: AndroidState) -> None:
        raise RuntimeError("subscriber bug")

    host.subscribe(broken)
    late = Changes()
    host.subscribe(late)
    fake.send_body(pcs_state=pcs_state())
    late.wait(1)
    assert host.link.connected
    assert host.state().pcs is not None


def test_subscribers_run_on_the_reader_thread(host, fake):
    threads = []
    host.subscribe(lambda s: threads.append(threading.current_thread().name))
    fake.send_body(pcs_state=pcs_state())
    assert wait_for(lambda: threads)
    assert threads == ["pcs-reader"]


# --- losing PCS -----------------------------------------------------------------------------


def test_pcs_leaving_clears_the_state_and_tells_subscribers(host, fake, changes):
    fake.send_body(user_state=user_state())
    fake.send_body(pcs_state=pcs_state())
    changes.wait(2)
    fake.close()
    last = changes.wait(3)[-1]
    assert last == AndroidState(connected=False, user=None, pcs=None)
    assert host.state() == last
    assert last.device_id is None


def test_close_clears_the_state_too(host, fake, changes):
    fake.send_body(user_state=user_state())
    changes.wait(1)
    host.close()
    assert changes.wait(2)[-1].user is None
    assert host.state().user is None


def test_state_comes_back_after_a_reconnect(host, ports, fake, changes):
    fake.send_body(user_state=user_state(device_id=1))
    changes.wait(1)
    fake.close()
    changes.wait(2)
    again = FakePcs(*ports)
    try:
        assert wait_for(lambda: host.link.connected)
        again.send_body(user_state=user_state(device_id=2))
        assert changes.wait(3)[-1].device_id == "2"
    finally:
        again.close()


def test_a_request_still_fails_at_once_when_pcs_leaves(host, fake):
    """Losing PCS clears the state and fails waiting requests: one hook, both jobs."""
    request = ipc_pb2.Datagram()
    request.set_locale_request.SetInParent()
    errors = []

    def ask() -> None:
        try:
            host.request(request, timeout=30)
        except pcs.Disconnected as e:
            errors.append(e)

    t = threading.Thread(target=ask)
    t.start()
    pcs.read_frame(fake.reads)  # the request arrived
    fake.close()
    t.join(TIMEOUT)
    assert len(errors) == 1


# --- the session phase ----------------------------------------------------------------------


def test_the_session_starts_out_stopped(host):
    state = host.state()
    assert state.session is Session.STOPPED and state.error is None


def test_a_session_change_reaches_subscribers(host, changes):
    host.set_session(Session.STARTING)
    host.set_session(Session.FAILED, "no bridge")
    seen = changes.wait(2)
    assert [(s.session, s.error) for s in seen] == [
        (Session.STARTING, None),
        (Session.FAILED, "no bridge"),
    ]
    assert host.state().session is Session.FAILED and host.state().error == "no bridge"


def test_setting_the_same_session_again_is_not_a_change(host, changes):
    host.set_session(Session.RUNNING)
    host.set_session(Session.RUNNING)
    host.set_session(Session.RUNNING, "now with a reason")  # the reason alone is a change
    time.sleep(0.1)
    assert len(changes.items) == 2


def test_the_session_survives_pcs_leaving(host, fake, changes):
    """PCS's state goes with PCS; the session phase is the daemon's, and stays."""
    host.set_session(Session.RUNNING)
    fake.send_body(user_state=user_state())
    changes.wait(2)
    fake.close()
    last = changes.wait(3)[-1]
    assert not last.connected and last.user is None
    assert last.session is Session.RUNNING


def test_subscribers_snapshots_carry_the_session(host, fake, changes):
    host.set_session(Session.RUNNING)
    fake.send_body(pcs_state=pcs_state())
    assert changes.wait(2)[-1].session is Session.RUNNING


# --- boot progress --------------------------------------------------------------------------


def test_boot_progress_starts_at_zero(host):
    assert host.state().boot == 0


def test_boot_progress_reaches_subscribers(host, changes):
    host.set_session(Session.RUNNING)
    host.set_boot(17)
    host.set_boot(60)
    assert [s.boot for s in changes.wait(3)] == [0, 17, 60]
    assert host.state().boot == 60


def test_boot_progress_only_rises(host, changes):
    host.set_session(Session.RUNNING)
    host.set_boot(60)
    host.set_boot(17)  # an older log line: ignored
    host.set_boot(60)  # no change
    time.sleep(0.1)
    assert [s.boot for s in changes.items] == [0, 60]
    assert host.state().boot == 60


@pytest.mark.parametrize("session", [Session.STOPPED, Session.STARTING, Session.FAILED])
def test_boot_progress_starts_again_when_the_session_leaves_running(host, changes, session):
    host.set_session(Session.RUNNING)
    host.set_boot(94)
    host.set_session(session)
    assert changes.wait(3)[-1].boot == 0
    host.set_session(Session.RUNNING)
    assert host.state().boot == 0  # the next run counts from the start


def test_boot_progress_survives_pcs_leaving(host, fake, changes):
    host.set_session(Session.RUNNING)
    host.set_boot(94)
    fake.close()
    assert wait_for(lambda: not host.state().connected)
    assert host.state().boot == 94


def test_arm_translation_is_unknown_at_first(host):
    assert host.state().arm_translation is None


def test_arm_translation_reaches_subscribers_once(host, changes):
    host.set_arm_translation(True)
    host.set_arm_translation(True)  # no change
    time.sleep(0.1)
    assert [s.arm_translation for s in changes.items] == [True]
    assert host.state().arm_translation is True


def test_arm_translation_outlives_the_session_changing(host):
    """A property of the image, not of one boot."""
    host.set_arm_translation(True)
    host.set_session(Session.STARTING)
    host.set_session(Session.RUNNING)
    assert host.state().arm_translation is True


def test_apps_are_unknown_at_first(host):
    assert host.state().apps is None


def test_apps_reach_subscribers_on_change_only(host, changes):
    from recess.host.pcs_host import InstalledApp

    apps = (InstalledApp("com.ludo.king", 425, 1),)
    host.set_apps(apps)
    host.set_apps(apps)
    host.set_apps(())
    time.sleep(0.1)
    assert [s.apps for s in changes.items] == [apps, ()]


def test_running_games_are_unknown_at_first(host):
    assert host.state().running is None


def test_running_games_reach_subscribers_on_change_only(host, changes):
    from recess.host.pcs_host import InstalledApp

    apps = (InstalledApp("com.ludo.king", 425, 1),)
    host.set_apps(apps, ())
    host.set_apps(apps, ())
    host.set_apps(apps, ("com.ludo.king",))  # same games, now running
    time.sleep(0.1)
    assert [s.running for s in changes.items] == [(), ("com.ludo.king",)]
    assert host.state().running == ("com.ludo.king",)


def test_apps_without_a_running_list_keep_the_last_one(host):
    from recess.host.pcs_host import InstalledApp

    host.set_apps((), ("com.ludo.king",))
    host.set_apps((InstalledApp("a.b", 1),))
    assert host.state().running == ("com.ludo.king",)


def test_a_subscriber_never_gets_an_older_state_last(monkeypatch):
    """Changes come from several threads: the slower one mustn't have the last word."""
    host = PcsHost()
    host.set_session(Session.RUNNING)
    seen: list[int] = []
    host.subscribe(lambda state: seen.append(state.boot))
    read, slow = host.state, threading.Event()

    def state():
        snapshot = read()
        if snapshot.boot == 10:
            slow.set()
            time.sleep(0.2)
        return snapshot

    monkeypatch.setattr(host, "state", state)
    first = threading.Thread(target=host.set_boot, args=(10,))
    first.start()
    assert slow.wait(5)
    host.set_boot(90)
    first.join(5)
    assert seen == [10, 90]
