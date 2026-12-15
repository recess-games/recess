"""The library the page shows: one LocalGame per Android game, its lifecycle worked out from
PCS's install sessions, the installed games and the page's own requests.
"""

import logging
from dataclasses import dataclass, field
from pathlib import Path

from recess.core import files
from recess.host.pcs_host import AndroidState, InstalledApp
from recess.proto.defs.play.games.battlestar.client.v1.proto.local_state_pb2 import (
    Lifecycle,
    LocalGame,
)
from recess.proto.defs.play.games.battlestar.service.v1.proto import ipc_pb2

log = logging.getLogger(__name__)

Session = ipc_pb2.AndroidInstallSession
LAUNCH_TIMEOUT_MS = 60_000  # a launch that never shows a process stops showing as launching
CANCELED = 2  # Finished.result: not in the enum (reserved there), but what PCS sends
COMPLETED = Session.Finished.COMPLETED
Uninstall = ipc_pb2.AndroidUninstallSession
UNINSTALL_FAILURES = {
    Uninstall.Finished.FAILED,
    Uninstall.Finished.FAILED_UNAVAILABLE,
    Uninstall.Finished.FAILED_REFUSED,
}


def local_game(
    package: str,
    state: "Lifecycle.LifecycleState.ValueType",
    installed: InstalledApp | None = None,
    session: ipc_pb2.AndroidInstallSession | None = None,
) -> LocalGame:
    """One LocalGame. Download progress comes from a downloading `session`: percentage and
    bytes for a first install, the percentage alone for an update."""
    game = LocalGame(platform=LocalGame.PLATFORM_ANDROID)
    game.game_id.android_package_name = package
    game.lifecycle.state = state
    if session is not None and session.WhichOneof("status") == "downloading":
        progress = session.downloading
        game.lifecycle.download_progress_percentage = progress.progress_percentage
        if state == Lifecycle.DOWNLOADING:
            total = progress.total_bytes or session.download_size_bytes
            if total:
                game.lifecycle.download_progress.bytes_downloaded = progress.finished_bytes
                game.lifecycle.download_progress.bytes_total = total
    if installed is not None:
        game.installed_version_info.version_code = installed.version_code
        if installed.installed_ms:
            game.installed_timestamp_ms = installed.installed_ms
    return game


def _latest(sessions) -> dict[str, ipc_pb2.AndroidInstallSession]:
    """Each package's newest session (PCS keeps finished ones in its list)."""
    latest: dict[str, ipc_pb2.AndroidInstallSession] = {}
    for s in sessions:
        old = latest.get(s.package_name)
        if old is None or s.started_timestamp_ms >= old.started_timestamp_ms:
            latest[s.package_name] = s
    return latest


ACTIVE = {
    # status: (first install, update)
    "pending": (Lifecycle.PENDING, Lifecycle.UPDATE_PENDING),
    "downloading": (Lifecycle.DOWNLOADING, Lifecycle.UPDATE_DOWNLOADING),
    "installing": (Lifecycle.INSTALLING, Lifecycle.UPDATE_INSTALLING),
    "canceling": (Lifecycle.STOPPING, Lifecycle.STOPPING),
}


@dataclass
class Library:
    """What the page's library is built from. `since_ms`: when the store started; finished
    sessions from before then (or before the page's latest request) are old news."""

    since_ms: int
    installed: tuple[InstalledApp, ...] = ()
    sessions: tuple[ipc_pb2.AndroidInstallSession, ...] = ()
    # Installs the page asked for that PCS hasn't picked up yet: package -> when (ms).
    requested: dict[str, int] = field(default_factory=dict)
    # Installs that couldn't even be handed to PCS: package -> when (ms).
    failed: dict[str, int] = field(default_factory=dict)
    # Games with a live process, as the daemon last read them.
    running: tuple[str, ...] = ()
    # Launches asked for that haven't shown a process yet: package -> when (ms).
    launching: dict[str, int] = field(default_factory=dict)
    # Uninstalls asked for, until Android no longer lists the game: package -> when (ms).
    uninstalling: dict[str, int] = field(default_factory=dict)
    # Games that went away: package -> when the install session PCS still lists finished (ms).
    gone: dict[str, int] = field(default_factory=dict)

    def uninstall(self, package: str, now_ms: int) -> None:
        self.uninstalling[package] = now_ms
        self.requested.pop(package, None)

    def uninstall_ended(self, package: str, asked_ms: int | None = None) -> bool:
        """The uninstall failed or went unanswered: the game is as installed again. With
        `asked_ms`, only the uninstall asked for then. Whether there was one."""
        return _drop(self.uninstalling, package, asked_ms)

    def request_ended(self, package: str, asked_ms: int) -> bool:
        """PCS never picked up the request made then. Whether it was still waiting."""
        return _drop(self.requested, package, asked_ms)

    def has(self, package: str) -> bool:
        return any(a.package == package for a in self.installed)

    def launch(self, package: str, now_ms: int) -> None:
        self.launching[package] = now_ms

    def launch_ended(self, package: str) -> None:
        """The launch finished (started, or gave up): the process check says which."""
        self.launching.pop(package, None)

    def is_launching(self, package: str, now_ms: int) -> bool:
        """A launch of `package` is still on its way (one past the timeout isn't)."""
        self._expire_launches(now_ms)
        return package in self.launching

    def _expire_launches(self, now_ms: int) -> None:
        for package, at in list(self.launching.items()):
            if now_ms - at > LAUNCH_TIMEOUT_MS:
                del self.launching[package]

    def request(self, package: str, now_ms: int) -> None:
        self.requested[package] = now_ms
        self.failed.pop(package, None)
        self.uninstalling.pop(package, None)

    def withdraw(self, package: str) -> None:
        """A request canceled before it reached PCS."""
        self.requested.pop(package, None)
        self.uninstalling.pop(package, None)

    def fail(self, package: str, now_ms: int) -> None:
        if self.requested.pop(package, None) is not None:
            self.failed[package] = now_ms

    def follow(self, state: AndroidState) -> None:
        """The daemon's latest: sessions while PCS is there; the installed games once read
        (until then, what was known before: the cache, or the last reading)."""
        before = {a.package for a in self.installed}
        if state.apps is not None:
            self.installed = state.apps
        if state.running is not None:
            self.running = state.running
        sessions = state.user.android_install_sessions.install_sessions if state.user else ()
        self.sessions = tuple(sessions)
        self._forget(before - {a.package for a in self.installed})
        for s in state.user.android_uninstall_sessions.uninstall_sessions if state.user else ():
            asked = self.uninstalling.get(s.package_name)
            if (
                asked is not None
                and s.WhichOneof("status") == "finished"
                and s.finished.result in UNINSTALL_FAILURES
                and s.finished.timestamp_ms >= asked
            ):
                reason = Uninstall.Finished.Result.Name(s.finished.result)
                log.error("%s: Android couldn't uninstall it (%s)", s.package_name, reason)
                del self.uninstalling[s.package_name]

    def _forget(self, packages: set[str]) -> None:
        """Games Android no longer lists. PCS still lists the session that installed them:
        remembered, so it isn't taken for a new install."""
        sessions = _latest(self.sessions)
        for package in packages:
            self.uninstalling.pop(package, None)
            self.failed.pop(package, None)
            session = sessions.get(package)
            if session is not None and session.WhichOneof("status") == "finished":
                self.gone[package] = session.finished.timestamp_ms

    def games(self, now_ms: int | None = None) -> list[LocalGame]:
        installed = {a.package: a for a in self.installed}
        if now_ms is not None:
            self._expire_launches(now_ms)
        games: dict[str, LocalGame] = {}
        for p, a in installed.items():
            if p in self.uninstalling:
                state = Lifecycle.UNINSTALLING
            elif p in self.running:
                self.launching.pop(p, None)
                state = Lifecycle.RUNNING
            elif p in self.launching:
                state = Lifecycle.LAUNCHING
            else:
                state = Lifecycle.INSTALLED
            games[p] = local_game(p, state, a)
        for package, session in _latest(self.sessions).items():
            status = session.WhichOneof("status")
            app = installed.get(package)
            if status in ACTIVE:
                state = ACTIVE[status][app is not None]
                games[package] = local_game(package, state, app, session)
                self.requested.pop(package, None)  # picked up
                self.failed.pop(package, None)
                continue
            if status != "finished":
                continue
            finished = session.finished
            asked = self.requested.get(package, self.failed.get(package, self.since_ms))
            if finished.timestamp_ms < asked:
                continue  # from before this request, or before the store started
            if finished.timestamp_ms <= self.gone.get(package, -1):
                continue  # installed it, and it was uninstalled since
            self.requested.pop(package, None)
            self.failed.pop(package, None)
            if app is not None or finished.result == CANCELED:
                continue  # installed (or an update that ended): as installed; canceled: dropped
            if finished.result == COMPLETED:
                # Done, but Android doesn't list it yet.
                games[package] = local_game(package, Lifecycle.INSTALLING)
            else:
                games[package] = local_game(package, Lifecycle.INSTALL_FAILURE)
        for package in self.requested:
            state = Lifecycle.UPDATE_PENDING if package in installed else Lifecycle.PENDING
            games[package] = local_game(package, state, installed.get(package))
        for package in self.failed:
            if package not in installed:
                games[package] = local_game(package, Lifecycle.INSTALL_FAILURE)
        return [games[p] for p in sorted(games)]


def _drop(asked: dict[str, int], package: str, asked_ms: int | None) -> bool:
    if package not in asked or asked_ms not in (None, asked[package]):
        return False
    del asked[package]
    return True


# --- the installed games, kept across starts -------------------------------------------------


def cache_path() -> Path:
    """$XDG_DATA_HOME/recess/android-apps.json."""
    return files.data_dir() / "android-apps.json"


def load_cache(path: Path | None = None) -> tuple[InstalledApp, ...]:
    """The installed games as last seen; none if there's no cache or it's unreadable."""
    path = path or cache_path()
    try:
        data = files.read_json_object(path, "installed games cache")
        if data is None:
            return ()
        return tuple(
            InstalledApp(a["package"], int(a["version_code"]), int(a.get("installed_ms", 0)))
            for a in data["apps"]
            if isinstance(a.get("package"), str) and a["package"]
        )
    except (ValueError, KeyError, TypeError, AttributeError) as e:
        log.warning("ignoring the installed games cache: %s", e)
        return ()


def save_cache(apps: tuple[InstalledApp, ...], path: Path | None = None) -> None:
    data = {
        "apps": [
            {"package": a.package, "version_code": a.version_code, "installed_ms": a.installed_ms}
            for a in apps
        ]
    }
    try:
        files.write_json_atomic(path or cache_path(), data, mode=0o644, dir_mode=0o700)
    except OSError as e:
        log.warning("can't save the installed games cache: %s", e)
