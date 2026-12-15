"""Android's readiness for the store: the official service's rules for
android_device_info, initializing and the boot progress, applied to the daemon's state."""

import pytest

from recess.host.pcs_host import AndroidState, Session
from recess.host.readiness import Readiness, account, boot_progress, live, readiness
from recess.proto.defs.play.games.battlestar.service.v1.proto import ipc_pb2

EMAIL = "me@example.com"
DEVICE_ID = 1234567890123456789
TOKEN = "consistency-token"


def user(
    device_id: int = DEVICE_ID,
    accounts: list[tuple[str, str, str]] | None = None,
    reported: bool = True,
) -> ipc_pb2.AndroidUserState:
    """User 0, with (email, auth status, token) accounts; `reported`: PCS sent its accounts."""
    out = ipc_pb2.AndroidUserState()
    out.phonesky_readiness_state.device_id = device_id
    if reported:
        out.android_accounts.SetInParent()
    for email, status, token in accounts or []:
        out.android_accounts.accounts.add(
            account_email=email, auth_status=status, battlestar_consistency_token=token
        )
    return out


def signed_in() -> ipc_pb2.AndroidUserState:
    return user(accounts=[(EMAIL, "Ok", TOKEN)])


def state(
    session: Session = Session.RUNNING,
    connected: bool = True,
    user_state: ipc_pb2.AndroidUserState | None = None,
    boot: int = 0,
) -> AndroidState:
    return AndroidState(connected, user_state, None, session=session, boot=boot)


# --- the account ----------------------------------------------------------------------------


def test_the_signed_in_account_is_found():
    found = account(state(user_state=signed_in()), EMAIL)
    assert found is not None and found.battlestar_consistency_token == TOKEN


def test_other_accounts_dont_count():
    other = user(accounts=[("someone@example.com", "Ok", TOKEN)])
    assert account(state(user_state=other), EMAIL) is None


def test_an_account_with_bad_authentication_doesnt_count():
    bad = user(accounts=[(EMAIL, "BadAuthentication", "")])
    assert account(state(user_state=bad), EMAIL) is None


def test_no_user_state_no_account():
    assert account(state(), EMAIL) is None


# --- live -----------------------------------------------------------------------------------


@pytest.mark.parametrize(
    "session, connected, expected",
    [
        (Session.RUNNING, True, True),
        (Session.RUNNING, False, False),
        (Session.STARTING, True, False),
        (Session.STOPPED, True, False),
        (Session.FAILED, False, False),
    ],
)
def test_pcs_state_is_live_only_while_running_and_connected(session, connected, expected):
    assert live(state(session, connected)) is expected


# --- boot progress --------------------------------------------------------------------------


@pytest.mark.parametrize("session", [Session.STOPPED, Session.STARTING, Session.FAILED])
def test_no_progress_unless_running(session):
    assert boot_progress(state(session, False, boot=94)) == 0


@pytest.mark.parametrize(
    "boot, progress",
    [(0, 5), (1, 5), (17, 17), (60, 50), (94, 75), (100, 80), (150, 80)],
)
def test_while_pcs_is_away_progress_follows_androids_boot(boot, progress):
    """5 + boot × 0.75: a later launch, as ours always count."""
    assert boot_progress(state(connected=False, boot=boot)) == progress


def test_pcs_connected_without_a_device_id_is_80():
    assert boot_progress(state()) == 80
    assert boot_progress(state(user_state=user(device_id=0))) == 80


def test_a_device_id_without_accounts_is_90():
    assert boot_progress(state(user_state=user())) == 90


def test_a_device_id_with_any_account_is_100():
    assert boot_progress(state(user_state=signed_in())) == 100
    other = user(accounts=[("someone@example.com", "BadAuthentication", "")])
    assert boot_progress(state(user_state=other)) == 100


def test_accounts_not_reported_yet_count_as_done():
    """As the official service: only accounts reported empty hold progress at 90."""
    assert boot_progress(state(user_state=user(reported=False))) == 100


# --- what LocalState gets -------------------------------------------------------------------


def test_ready():
    assert readiness(state(user_state=signed_in()), EMAIL) == Readiness(
        device_id=str(DEVICE_ID),
        consistency_token=TOKEN,
        initializing=False,
        progress=100,
    )


def test_nothing_running_is_not_ready_and_not_initializing():
    assert readiness(state(Session.STOPPED, False), EMAIL) == Readiness()


def test_a_failed_session_is_not_initializing():
    assert readiness(state(Session.FAILED, False), EMAIL) == Readiness()


def test_starting_is_initializing_at_zero():
    assert readiness(state(Session.STARTING, False), EMAIL) == Readiness(initializing=True)


def test_running_while_android_boots():
    assert readiness(state(connected=False, boot=60), EMAIL) == Readiness(
        initializing=True, progress=50
    )


def test_a_device_id_without_the_account_is_still_initializing():
    """The page needs the device id early, but Android isn't set up until the account is in."""
    assert readiness(state(user_state=user()), EMAIL) == Readiness(
        device_id=str(DEVICE_ID), initializing=True, progress=90
    )


def test_an_account_with_bad_authentication_is_still_initializing():
    bad = user(accounts=[(EMAIL, "BadAuthentication", "")])
    got = readiness(state(user_state=bad), EMAIL)
    assert got.initializing and got.consistency_token == ""


def test_another_accounts_token_isnt_used():
    other = user(accounts=[("someone@example.com", "Ok", TOKEN)])
    got = readiness(state(user_state=other), EMAIL)
    assert got.consistency_token == "" and got.initializing


def test_stale_state_after_pcs_left_is_not_ready():
    """PCS's last word stays in no snapshot once it's gone; even if it did, it isn't used."""
    got = readiness(state(connected=False, user_state=signed_in(), boot=94), EMAIL)
    assert got.device_id == "" and got.consistency_token == ""
    assert got.initializing


def test_stale_state_after_the_session_stopped_is_not_ready():
    got = readiness(state(Session.STOPPED, True, signed_in()), EMAIL)
    assert got == Readiness()
