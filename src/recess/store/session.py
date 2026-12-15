"""One open store: its window, its headers, and what happens when the page asks for something."""

import logging
import time
from collections.abc import Callable
from dataclasses import replace
from pathlib import Path

from PySide6.QtCore import QTimer
from PySide6.QtWidgets import QApplication

from recess.core import state
from recess.core.display import native
from recess.core.machine import MachineInfo, has_houdini
from recess.core.tier import Tier
from recess.core.tokens import TokenProvider
from recess.host.pcs_host import AndroidState, Session
from recess.host.readiness import readiness
from recess.proto.defs.play.games.battlestar.client.v1.proto.desktop_pb2 import (
    PLATFORM_PC,
    DesktopRequest,
    UninstallGameRequest,
)
from recess.proto.defs.play.games.battlestar.client.v1.proto.local_state_pb2 import Lifecycle
from recess.store import context, headers, library
from recess.store.android import AndroidFeed
from recess.store.installer import Installer, is_android
from recess.store.library import Library
from recess.store.refresh import TokenRefresher
from recess.store.screens import physical_size
from recess.store.webstate import WebState, local_state_request
from recess.store.window import StoreWindow

log = logging.getLogger(__name__)

# An update or uninstall that Android shows no sign of by then has come to nothing (an update
# for a game that's up to date, say): the game shows as installed again.
NO_ANSWER_MS = 120_000


class StoreSession:
    def __init__(
        self,
        email: str,
        tokens: TokenProvider,
        windows_id: str,
        machine: MachineInfo,
        tier: Tier,
        lang: str,
        app: QApplication,
        houdini_support: bool,
        data_dir: Path,
    ):
        self.data_dir = data_dir
        self.email = email
        self.tokens = tokens
        self.windows_id = windows_id
        self.lang = lang
        self.houdini_support = houdini_support
        self.machine, self.tier = machine, tier

        # The installed games as last seen, so Play shows before Android is up.
        self.library = Library(since_ms=_now_ms(), installed=library.load_cache())
        self._cached_apps = self.library.installed
        # Installs, updates and uninstalls asked for before Android was ready: sent once it is.
        self._waiting: dict[str, Callable[[], object]] = {}

        account = state.ensure_account(email)
        self.onboarded = account.onboarded
        self.web_state = WebState(
            email,
            account.instance_id,
            machine,
            tier,
            onboarded_accounts=state.load().onboarded_accounts,
            houdini_support=houdini_support,
        )

        self.window = StoreWindow(
            headers=self.headers(),
            initial=self.web_state.initial_requests,
            on_request=self.handle,
            lang=self.lang,
            data_dir=self.data_dir,
            profile_parent=app,
        )
        self.web_state.games = self.library.games()
        self.android = AndroidFeed(self.on_android_state, parent=app)
        self.installer = Installer(
            self.on_install_failed,
            parent=app,
            on_launched=self.on_launch_ended,
            on_uninstall_failed=self.on_uninstall_failed,
        )
        self.refresher = TokenRefresher(tokens, self.on_new_token, parent=app)

    def headers(self) -> list[tuple[bytes, bytes]]:
        ctx = context.build_context(
            windows_id=self.windows_id,
            machine=self.machine,
            tier=self.tier,
            houdini_support=self.houdini_support,
            onboarded_accounts=self.web_state.onboarded_accounts,
            onboarding_required=not self.onboarded,
            device_id=self.web_state.android.device_id,
            consistency_token=self.web_state.android.consistency_token,
        )
        return headers.token_headers(self.tokens.access_token(), ctx)

    def handle(self, request: DesktopRequest) -> None:
        match request.WhichOneof("request"):
            case "complete_onboarding_request":
                self.complete_onboarding()
            case "install_game_request":
                self.install(request)
            case "cancel_install_request":
                self.cancel_install(request.cancel_install_request.package_name)
            case "launch_game_request":
                self.launch(request.launch_game_request.package_name)
            case "update_game_request":
                self.update(request.update_game_request.package_name)
            case "uninstall_game_request":
                self.uninstall(request.uninstall_game_request)

    def load_page(self) -> None:
        """Load the store page (once; later calls do nothing)."""
        self.window.load_store()

    def on_android_state(self, state: AndroidState) -> None:
        """A state from the daemon: LocalState follows it, pushed when what the page sees
        changes."""
        # The page loads once Waydroid is done changing the host's network (RUNNING means
        # settled), or there's nothing to wait for (stopped, failed, no daemon).
        if state.session != Session.STARTING:
            self.load_page()
        new = readiness(state, self.email)
        old = self.web_state.android
        # Within one run the bar only moves forward (a PCS that reconnects doesn't send it
        # back); it starts again when the session does.
        if state.session == Session.RUNNING:
            new = replace(new, progress=max(new.progress, old.progress))
        self.web_state.android = new
        arm_support_changed = self._follow_translation(state.arm_translation)
        id_or_token_changed = (
            new.device_id != old.device_id or new.consistency_token != old.consistency_token
        )
        if id_or_token_changed:
            log.info("Android %s", "ready" if new.consistency_token else "not ready")
        # The context header repeats three things from LocalState: the device id, the account's
        # token and ARM support. The page may send requests as soon as it gets the new
        # LocalState, and those must already carry the new header: so the header goes first.
        if id_or_token_changed or arm_support_changed:
            self.window.set_headers(self.headers())
        if new != old or arm_support_changed:
            self.window.push(local_state_request(self.web_state.local_state()))
        self.library.follow(state)
        if state.apps is not None and state.apps != self._cached_apps:
            library.save_cache(state.apps)
            self._cached_apps = state.apps
        self._push_library()
        if self._ready():
            waiting, self._waiting = self._waiting, {}
            for send in waiting.values():
                send()

    def install(self, request: DesktopRequest) -> None:
        """The page's Install: PENDING at once; sent to PCS now, or once Android is ready."""
        install = request.install_game_request
        if not is_android(install):
            log.info("%s: not an Android game: ignored", install.package_name)
            return
        self.library.request(install.package_name, _now_ms())
        self._push_library()
        self._when_ready(
            install.package_name, "install", lambda: self.installer.install(install, self.email)
        )

    def update(self, package: str) -> None:
        """The page's Update: UPDATE_PENDING at once. A running game is closed first."""
        if not self.library.has(package):
            log.info("%s: not installed: nothing to update", package)
            return
        self.library.request(package, _now_ms())
        self._push_library()
        self._when_ready(package, "update", lambda: self._send_update(package))

    def _send_update(self, package: str) -> None:
        asked = _now_ms()  # counted from when it's sent
        self.library.request(package, asked)
        self.installer.update(package, self.email, running=package in self.library.running)
        self._expire(package, "update", lambda: self.library.request_ended(package, asked))

    def uninstall(self, request: UninstallGameRequest) -> None:
        """The page's Uninstall: UNINSTALLING until Android no longer lists the game."""
        package = request.package_name
        if request.platform == PLATFORM_PC or not self.library.has(package):
            log.info("%s: not an installed Android game: ignored", package)
            return
        self.library.uninstall(package, _now_ms())
        self._push_library()
        self._when_ready(package, "uninstall", lambda: self._send_uninstall(package))

    def _send_uninstall(self, package: str) -> None:
        asked = _now_ms()
        self.library.uninstall(package, asked)
        self.installer.uninstall(package)
        self._expire(package, "uninstall", lambda: self.library.uninstall_ended(package, asked))

    def on_uninstall_failed(self, package: str) -> None:
        self.library.uninstall_ended(package)
        self._push_library()

    def _when_ready(self, package: str, what: str, send: Callable[[], object]) -> None:
        """Send now, or once Android is ready. A game's latest request replaces one waiting."""
        if self._ready():
            self._waiting.pop(package, None)
            send()
        else:
            log.info("%s: will %s once Android is ready", package, what)
            self._waiting[package] = send

    def _expire(self, package: str, what: str, end: Callable[[], bool]) -> None:
        """After a while, `end` the request if it's still the one waiting."""

        def expire() -> None:
            if end():
                log.warning("%s: nothing came of its %s", package, what)
                self._push_library()

        QTimer.singleShot(NO_ANSWER_MS, expire)

    def on_new_token(self) -> None:
        self.window.set_headers(self.headers())

    def cancel_install(self, package: str) -> None:
        if self._waiting.pop(package, None) is not None:
            self.library.withdraw(package)  # it never left: nothing to tell PCS
            self._push_library()
            return
        self.installer.cancel(package)

    def launch(self, package: str) -> None:
        """Play: LAUNCHING at once, then RUNNING once the game has a process."""
        now = _now_ms()
        if self.library.is_launching(package, now):
            return  # already on its way
        self.library.launch(package, now)
        self._push_library()
        # The native resolution of the monitor the store is on.
        screen = self.window.screen()
        display = native(physical_size(screen)) if screen is not None else None
        self.installer.launch(package, display)

    def on_launch_ended(self, package: str, started: bool) -> None:
        """A launch that failed goes back to INSTALLED; one that started stays LAUNCHING
        until the daemon's running list has the game."""
        if not started:
            self.library.launch_ended(package)
            self._push_library()

    def on_install_failed(self, package: str) -> None:
        self.library.fail(package, _now_ms())
        self._push_library()

    def _ready(self) -> bool:
        return bool(self.web_state.android.consistency_token)

    def _push_library(self) -> None:
        """LibraryState, when what it says has changed, with a new version every time."""
        games = self.library.games(_now_ms())
        if games == self.web_state.games:
            return
        _log_changes(self.web_state.games, games)
        self.web_state.games = games
        self.web_state.library_version += 1
        self.window.push(self.web_state.library_request())

    def _follow_translation(self, arm_translation: bool | None) -> bool:
        """What Android says about ARM code, remembered for the next start. True when it changed:
        the header and LocalState are the caller's to update."""
        if arm_translation is None:
            return False
        if state.load().arm_translation != arm_translation:
            state.set_arm_translation(arm_translation)
        supported = has_houdini(self.machine.arch, arm_translation)
        if supported == self.houdini_support:
            return False
        log.info("ARM games %s", "supported" if supported else "not supported")
        self.houdini_support = self.web_state.houdini_support = supported
        return True

    def complete_onboarding(self) -> None:
        new = state.mark_onboarded(self.email)
        self.onboarded = True
        self.web_state.onboarded_accounts = new.onboarded_accounts
        self.window.set_headers(self.headers())
        self.window.push(local_state_request(self.web_state.local_state()))


def _now_ms() -> int:
    return int(time.time() * 1000)


def _log_changes(old, new) -> None:
    before = {g.game_id.android_package_name: g.lifecycle for g in old}
    for game in new:
        package, lifecycle = game.game_id.android_package_name, game.lifecycle
        previous = before.pop(package, None)
        if previous is not None and previous.state == lifecycle.state:
            continue
        name = Lifecycle.LifecycleState.Name(lifecycle.state)
        log.info("%s: %s", package, name)
    for package in before:
        log.info("%s: gone from the library", package)
