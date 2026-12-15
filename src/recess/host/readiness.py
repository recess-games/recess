"""Is Android ready for the store, and how far along is it?"""

from dataclasses import dataclass

from recess.host.pcs_host import AndroidState, Session
from recess.proto.defs.play.games.battlestar.service.v1.proto import ipc_pb2

# An account Android has but can't use: it's added again.
BAD_AUTHENTICATION = "BadAuthentication"

BOOT_MULTIPLIER = 0.75  # Android's boot is this much of the store's progress bar
MINIMUM_RUNNING_PROGRESS = 5
NO_ACCOUNT_PROGRESS = 90
DONE = 100


@dataclass(frozen=True)
class Readiness:
    """What LocalState says about Android: android_device_info, and emulator_info's
    initializing and initialization_progress. Empty strings: not known, or not ready."""

    device_id: str = ""
    consistency_token: str = ""
    initializing: bool = False
    progress: int = 0


def account(state: AndroidState, email: str) -> ipc_pb2.AccountInfo | None:
    """The signed-in account in Android user 0, if it's there and usable."""
    if state.user is None:
        return None
    for info in state.user.android_accounts.accounts:
        if info.account_email == email:
            return None if info.auth_status == BAD_AUTHENTICATION else info
    return None


def live(state: AndroidState) -> bool:
    """PCS's state is true now: the session runs and PCS is connected. After either goes,
    whatever PCS last said is stale."""
    return state.session == Session.RUNNING and state.connected


def boot_progress(state: AndroidState) -> int:
    """The store's progress bar, in percent."""
    if state.session != Session.RUNNING:
        return 0
    if not state.connected:
        return MINIMUM_RUNNING_PROGRESS + int(min(state.boot, 100) * BOOT_MULTIPLIER)
    if state.user is None or state.device_id is None:
        return MINIMUM_RUNNING_PROGRESS + int(100 * BOOT_MULTIPLIER)
    accounts = state.user.android_accounts
    if state.user.HasField("android_accounts") and not accounts.accounts:
        return NO_ACCOUNT_PROGRESS
    return DONE


def readiness(state: AndroidState, email: str) -> Readiness:
    """LocalState's view of Android for the signed-in `email`.

    Device info only while PCS's state is live: stale state would tell the page Android is
    ready while it's off. Initializing while the session starts, or while it runs without the
    account ready in Android."""
    signed_in = account(state, email) if live(state) else None
    device_id = (state.device_id or "") if live(state) else ""
    initializing = state.session == Session.STARTING or (
        state.session == Session.RUNNING and signed_in is None
    )
    return Readiness(
        device_id=device_id,
        consistency_token=signed_in.battlestar_consistency_token if signed_in else "",
        initializing=initializing,
        progress=boot_progress(state),
    )
