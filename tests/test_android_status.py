"""`recess android status`: what it prints, how --wait waits, and its
exit codes. The daemon client is faked."""

import pytest

import recess.__main__ as cli
from recess.host.client import DaemonError
from recess.host.pcs_host import AndroidState, Session
from recess.proto.defs.play.games.battlestar.service.v1.proto import ipc_pb2

DEVICE_ID = 0xF123456789ABCDEF


def user_state(device_id: int = DEVICE_ID) -> ipc_pb2.AndroidUserState:
    user = ipc_pb2.AndroidUserState()
    user.user_id.SetInParent()
    if device_id:
        user.phonesky_readiness_state.device_id = device_id
    return user


def state(connected=True, device_id=DEVICE_ID, session=Session.RUNNING, error=None) -> AndroidState:
    user = user_state(device_id) if connected else None
    return AndroidState(connected, user, None, session, error)


NOT_YET = state(connected=False)
READY = state()


class FakeClient:
    """Answers status() with each state in turn, then the last one forever."""

    def __init__(self, states):
        self.states = list(states)
        self.asked = 0

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        pass

    def status(self):
        self.asked += 1
        return self.states[min(self.asked, len(self.states)) - 1]


@pytest.fixture
def daemon(monkeypatch):
    """daemon(states) makes `connect()` answer with these; records connect's arguments."""
    made = {}

    def make(*states, error: Exception | None = None):
        fake = FakeClient(states)

        def connect(start=True, timeout=10):
            made["start"] = start
            if error:
                raise error
            return fake

        monkeypatch.setattr(cli.client, "connect", connect)
        return fake

    monkeypatch.setattr(cli.time, "sleep", lambda s: None)
    return make


# --- output ---------------------------------------------------------------------------------


def test_a_ready_android():
    assert cli.format_android_status(READY).splitlines() == [
        "Session:   running",
        "PCS:       connected",
        f"Device id: {DEVICE_ID}",
        "Accounts:  none",
        "Installs:  none",
    ]


def test_nothing_known_yet():
    out = cli.format_android_status(AndroidState(False, None, None, Session.STARTING))
    assert out.splitlines()[:3] == [
        "Session:   starting",
        "PCS:       not connected",
        "Device id: unknown",
    ]


def test_a_failed_session_shows_why():
    out = cli.format_android_status(
        AndroidState(False, None, None, Session.FAILED, "Waydroid isn't installed")
    )
    assert out.splitlines()[0] == "Session:   failed: Waydroid isn't installed"


def test_accounts_with_their_status():
    s = state()
    accounts = s.user.android_accounts.accounts
    accounts.add(account_email="a@b.c", auth_status="Ok", battlestar_consistency_token="t")
    accounts.add(account_email="d@e.f")
    accounts.add(account_email="g@h.i", auth_status="Ok")
    out = cli.format_android_status(s)
    assert (
        "Accounts:  a@b.c (Ok), d@e.f (not signed in), g@h.i (Ok, no store token yet)"
        in out.splitlines()
    )


def test_install_sessions_with_their_phase():
    s = state()
    sessions = s.user.android_install_sessions.install_sessions
    a = sessions.add(package_name="com.example.game")
    a.downloading.progress_percentage = 40
    sessions.add(package_name="com.example.other").installing.SetInParent()
    sessions.add(package_name="com.example.queued")  # no phase reported
    out = cli.format_android_status(s)
    assert (
        "Installs:  com.example.game: downloading 40%, com.example.other: installing, "
        "com.example.queued: unknown"
    ) in out.splitlines()


def test_the_device_id_is_decimal_and_unsigned():
    assert f"Device id: {DEVICE_ID}" in cli.format_android_status(READY)
    assert str(DEVICE_ID) == "17375808098319191535"


# --- the command ----------------------------------------------------------------------------


def test_status_prints_and_exits_0(daemon, capsys):
    daemon(READY)
    assert cli.main(["android", "status"]) == 0
    assert "PCS:       connected" in capsys.readouterr().out


@pytest.mark.parametrize("set_up", [True, False])
def test_status_says_when_setup_has_to_run_again(daemon, capsys, monkeypatch, set_up):
    monkeypatch.setattr(cli.container, "is_set_up", lambda: set_up)
    daemon(READY)
    assert cli.main(["android", "status"]) == 0
    assert ("recess android setup" in capsys.readouterr().err) is not set_up


def test_status_starts_the_daemon(daemon):
    """The done-when command: it brings Android up if needed."""
    daemon(READY)
    cli.main(["android", "status"])


def test_without_wait_it_reports_what_is(daemon, capsys):
    fake = daemon(NOT_YET, READY)
    assert cli.main(["android", "status"]) == 0
    assert fake.asked == 1
    assert "PCS:       not connected" in capsys.readouterr().out


def test_wait_waits_for_pcs_and_the_device_id(daemon, capsys):
    connected_no_id = state(device_id=0)
    fake = daemon(state(connected=False, session=Session.STARTING), NOT_YET, connected_no_id, READY)
    assert cli.main(["android", "status", "--wait", "60"]) == 0
    assert fake.asked == 4
    assert f"Device id: {DEVICE_ID}" in capsys.readouterr().out


def test_wait_gives_up_at_its_deadline(daemon, capsys, monkeypatch):
    now = [0.0]

    def sleep(seconds):
        now[0] += seconds

    monkeypatch.setattr(cli.time, "sleep", sleep)
    monkeypatch.setattr(cli.time, "monotonic", lambda: now[0])
    fake = daemon(NOT_YET)
    assert cli.main(["android", "status", "--wait", "5"]) == 1
    assert 5 <= fake.asked <= 7
    assert "PCS:       not connected" in capsys.readouterr().out


def test_wait_stops_at_a_failure(daemon, capsys):
    failed = AndroidState(False, None, None, Session.FAILED, "the session didn't come up")
    fake = daemon(state(connected=False, session=Session.STARTING), failed, READY)
    assert cli.main(["android", "status", "--wait", "60"]) == 1
    assert fake.asked == 2
    assert "failed: the session didn't come up" in capsys.readouterr().out


def test_wait_stops_when_the_session_stops(daemon):
    stopped = AndroidState(False, None, None, Session.STOPPED)
    fake = daemon(NOT_YET, stopped, READY)
    assert cli.main(["android", "status", "--wait", "60"]) == 1
    assert fake.asked == 2


def test_a_failed_session_exits_1_even_without_wait(daemon):
    daemon(AndroidState(False, None, None, Session.FAILED, "no"))
    assert cli.main(["android", "status"]) == 1


def test_the_daemon_failing_is_an_error_message(daemon, capsys):
    daemon(error=DaemonError("the PCS daemon didn't start: denied"))
    assert cli.main(["android", "status"]) == 1
    captured = capsys.readouterr()
    assert captured.out == ""
    assert "error: the PCS daemon didn't start: denied" in captured.err


def test_the_daemon_going_away_mid_wait(daemon, capsys, monkeypatch):
    fake = daemon(NOT_YET)

    def gone():
        raise DaemonError("the daemon closed the connection")

    monkeypatch.setattr(fake, "status", gone)
    assert cli.main(["android", "status", "--wait", "5"]) == 1
    assert "error: the daemon closed the connection" in capsys.readouterr().err
