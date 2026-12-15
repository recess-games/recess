"""Local state of this install: the Windows id, a record per account (its instance id), and
per-game settings. Signing out never touches it.
"""

import math
from dataclasses import asdict, dataclass, field, replace
from pathlib import Path
from uuid import uuid4

from recess.core import files

FULLSCREEN = "fullscreen"
WINDOWED = "windowed"
WINDOW_MODES = (FULLSCREEN, WINDOWED)
IDLE_STOP_MINUTES = 5  # the default


@dataclass(frozen=True)
class Account:
    instance_id: str = ""
    onboarded: bool = False


@dataclass(frozen=True)
class State:
    windows_id: str = ""  # "" until generated
    accounts: dict[str, Account] = field(default_factory=dict)
    # Whether Android ran ARM code when last seen; None: never seen.
    arm_translation: bool | None = None
    # Each game's window mode as last chosen; a game without one opens windowed.
    window_modes: dict[str, str] = field(default_factory=dict)
    # Android stops after this long unused; 0: never.
    idle_stop_minutes: float = IDLE_STOP_MINUTES

    @property
    def onboarded_accounts(self) -> int:
        return sum(a.onboarded for a in self.accounts.values())


def default_path() -> Path:
    """$XDG_DATA_HOME/recess/state.json, falling back to ~/.local/share."""
    return files.data_dir() / "state.json"


def _load_account(email: str, data: object, path: Path) -> Account:
    if not isinstance(data, dict):
        raise ValueError(  # noqa: TRY004
            f"state file {path} has an invalid entry for account '{email}'"
        )

    instance_id = data.get("instance_id", "")
    if not isinstance(instance_id, str):
        raise ValueError(  # noqa: TRY004
            f"state file {path} has an invalid 'instance_id' for account '{email}'"
        )
    onboarded = data.get("onboarded", False)
    if not isinstance(onboarded, bool):
        raise ValueError(  # noqa: TRY004
            f"state file {path} has an invalid 'onboarded' for account '{email}'"
        )

    return Account(instance_id=instance_id, onboarded=onboarded)


def load(path: Path | None = None) -> State:
    """Read the state. A missing file is a fresh install: an empty State.

    Raises ValueError if the file exists but is corrupt. Fields it doesn't know are ignored.
    """
    path = path or default_path()
    data = files.read_json_object(path, "state")
    if data is None:
        return State()

    windows_id = data.get("windows_id", "")
    if not isinstance(windows_id, str):
        raise ValueError(f"state file {path} has an invalid 'windows_id'")  # noqa: TRY004

    account_data = data.get("accounts", {})
    accounts: dict[str, Account] = {}
    if not isinstance(account_data, dict):
        raise ValueError(f"state file {path} has an invalid 'accounts'")  # noqa: TRY004
    for email, entry in account_data.items():
        account = _load_account(email, entry, path)
        accounts[email] = account

    arm_translation = data.get("arm_translation")
    if arm_translation is not None and not isinstance(arm_translation, bool):
        raise ValueError(f"state file {path} has an invalid 'arm_translation'")
    window_modes = data.get("window_modes", {})
    if not isinstance(window_modes, dict) or not all(
        isinstance(k, str) and v in WINDOW_MODES for k, v in window_modes.items()
    ):
        raise ValueError(f"state file {path} has an invalid 'window_modes'")
    idle_stop = data.get("idle_stop_minutes", IDLE_STOP_MINUTES)
    if not _is_minutes(idle_stop):
        raise ValueError(f"state file {path} has an invalid 'idle_stop_minutes'")
    return State(
        windows_id=windows_id,
        accounts=accounts,
        arm_translation=arm_translation,
        window_modes=window_modes,
        idle_stop_minutes=idle_stop,
    )


def _is_minutes(value: object) -> bool:
    return (
        isinstance(value, int | float)
        and not isinstance(value, bool)
        and math.isfinite(value)
        and value >= 0
    )


def save(state: State, path: Path | None = None) -> None:
    """Write the state atomically (file 0600, new folder 0700)."""
    files.write_json_atomic(path or default_path(), asdict(state), mode=0o600)


def ensure_windows_id(path: Path | None = None) -> str:
    """The install's Windows id: a random UUID, generated and saved on first use."""
    path = path or default_path()
    with files.locked(path):
        state = load(path)
        if state.windows_id:
            return state.windows_id

        windows_id = str(uuid4())
        save(replace(state, windows_id=windows_id), path)
        return windows_id


def ensure_account(email: str, path: Path | None = None) -> Account:
    """The account's record, with an instance id generated and saved on first use."""
    path = path or default_path()
    with files.locked(path):
        state = load(path)
        account = state.accounts.get(email, Account())
        if account.instance_id:
            return account

        account = replace(account, instance_id=str(uuid4()))
        save(replace(state, accounts={**state.accounts, email: account}), path)
        return account


def mark_onboarded(email: str, path: Path | None = None) -> State:
    """Mark an account as onboarded."""
    path = path or default_path()
    with files.locked(path):
        state = load(path)
        account = state.accounts.get(email, Account())
        if account.onboarded:
            return state

        account = replace(account, onboarded=True)
        updated = replace(state, accounts={**state.accounts, email: account})
        save(updated, path)
        return updated


def set_arm_translation(supported: bool, path: Path | None = None) -> State:
    """Remember whether Android runs ARM code."""
    path = path or default_path()
    with files.locked(path):
        current = load(path)
        if current.arm_translation == supported:
            return current
        updated = replace(current, arm_translation=supported)
        save(updated, path)
        return updated


def window_mode(package: str, path: Path | None = None) -> str:
    """The game's window mode: the one last chosen, else windowed."""
    return load(path).window_modes.get(package, WINDOWED)


def set_window_mode(package: str, mode: str, path: Path | None = None) -> State:
    """Remember the game's window mode for its later launches."""
    if mode not in WINDOW_MODES:
        raise ValueError(f"not a window mode: {mode}")
    path = path or default_path()
    with files.locked(path):
        current = load(path)
        if current.window_modes.get(package) == mode:
            return current
        updated = replace(current, window_modes={**current.window_modes, package: mode})
        save(updated, path)
        return updated


def set_idle_stop(minutes: float, path: Path | None = None) -> State:
    """How long Android may go unused before it's stopped; 0: never."""
    if not _is_minutes(minutes):
        raise ValueError(f"not a number of minutes: {minutes}")
    path = path or default_path()
    with files.locked(path):
        updated = replace(load(path), idle_stop_minutes=minutes)
        save(updated, path)
        return updated
