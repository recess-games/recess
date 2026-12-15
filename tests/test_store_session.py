"""StoreSession: startup state, request handling and onboarding completion.

The window is replaced by a fake that records what the session gives it, so these tests need no
browser and never touch the network. The real window's interceptor and bridge are tested in
test_store_bridge.py and test_store_navigator.py.
"""

from pathlib import Path

import pytest

from recess.core import state
from recess.core.encoding import b64url_decode
from recess.core.machine import CpuInfo, MachineInfo, has_houdini
from recess.core.state import Account, State
from recess.core.tier import Tier
from recess.host.pcs_host import AndroidState, InstalledApp, Session
from recess.proto.defs.play.games.battlestar.client.v1.proto import (
    client_context_pb2,
    desktop_pb2,
    local_state_pb2,
    web_pb2,
)
from recess.proto.defs.play.games.battlestar.service.v1.proto import ipc_pb2
from recess.store import library
from recess.store import session as session_module
from recess.store.session import StoreSession

EMAIL = "me@example.com"
WINDOWS_ID = "3f2b9c1e-7a4d-4e8b-9f02-5c6d7e8f9a0b"
SESSION_LOG = "recess.store.session"


class FakeWindow:
    """Records what StoreSession hands the window."""

    def __init__(self, *, headers, lang, data_dir, profile_parent, initial, on_request):
        self.headers = headers
        self.header_history = [headers]
        self.lang = lang
        self.data_dir = data_dir
        self.initial = initial
        self.on_request = on_request
        self.pushes: list[web_pb2.WebRequest] = []

    loads = 0

    def load_store(self):
        self.loads = 1  # the window loads once, however often asked

    def set_headers(self, headers):
        self.headers = headers
        self.header_history.append(headers)

    def push(self, request):
        self.pushes.append(request)

    screen_value: object = None  # what screen() gives: no screen unless a test sets one

    def screen(self):
        return self.screen_value


class FakeScreen:
    """A 3440x1440 monitor at scale 1."""

    def geometry(self):
        from PySide6.QtCore import QRect

        return QRect(0, 0, 3440, 1440)

    def devicePixelRatio(self):
        return 1.0


class FakeFeed:
    """The Android feed, without a daemon: tests call the session's handler themselves."""

    def __init__(self, on_state, parent=None):
        self.on_state = on_state
        self.started = False

    def start(self):
        self.started = True

    def stop(self):
        pass


class FakeInstaller:
    """Records what would go to PCS; tests report failures through on_failed themselves."""

    def __init__(self, on_failed, parent=None, on_launched=None, on_uninstall_failed=None):
        self.on_failed = on_failed
        self.on_uninstall_failed = on_uninstall_failed
        self.updates: list[tuple[str, str, bool]] = []  # (package, email, running)
        self.uninstalls: list[str] = []
        self.on_launched = on_launched
        self.launches: list[str] = []
        self.displays: list = []  # what each launch was asked to run at
        self.installs: list[tuple[str, str, str]] = []  # (package, email, acquisition token)
        self.cancels: list[str] = []

    def install(self, request, email):
        self.installs.append((request.package_name, email, request.acquisition_token))

    def cancel(self, package):
        self.cancels.append(package)

    def update(self, package, email, running):
        self.updates.append((package, email, running))

    def uninstall(self, package):
        self.uninstalls.append(package)

    def launch(self, package, display=None):
        self.launches.append(package)
        self.displays.append(display)


class FakeTokens:
    def __init__(self):
        self.calls = 0

    def access_token(self, force: bool = False) -> str:
        self.calls += 1
        return f"token-{self.calls}"


def machine(arch: str = "x86_64") -> MachineInfo:
    return MachineInfo(
        cpu=CpuInfo(vendor="AuthenticAMD", physical_cores=6, logical_cores=12),
        arch=arch,
        initial_clock_mhz=3600,
        max_clock_mhz=4400,
        memory_bytes=None,
        installed_memory_mb=16384,
        vram_bytes=8 * 1024**3,
    )


@pytest.fixture
def data_home(monkeypatch, tmp_path) -> Path:
    monkeypatch.setenv("XDG_DATA_HOME", str(tmp_path))
    monkeypatch.setattr(session_module, "StoreWindow", FakeWindow)
    monkeypatch.setattr(session_module, "AndroidFeed", FakeFeed)
    monkeypatch.setattr(session_module, "Installer", FakeInstaller)
    return tmp_path


def make_session(
    arch: str = "x86_64", email: str = EMAIL, arm_translation: bool | None = None
) -> StoreSession:
    m = machine(arch)
    return StoreSession(
        email=email,
        tokens=FakeTokens(),  # type: ignore[arg-type]
        windows_id=WINDOWS_ID,
        machine=m,
        tier=Tier.GOLD,
        lang="en",
        app=None,  # type: ignore[arg-type]
        houdini_support=has_houdini(m.arch, arm_translation),
        data_dir=Path("/unused"),
    )


def window_of(s: StoreSession) -> FakeWindow:
    return s.window  # type: ignore[return-value]


def context_of(headers) -> client_context_pb2.BattlestarClientContext:
    value = dict(headers)[b"battlestar-client-context"]
    return client_context_pb2.BattlestarClientContext.FromString(b64url_decode(value.decode()))


def request(kind: str, package: str | None = None) -> desktop_pb2.DesktopRequest:
    req = desktop_pb2.DesktopRequest()
    inner = getattr(req, kind)
    inner.SetInParent()
    if package is not None:
        inner.package_name = package
    return req


ONBOARDING = "complete_onboarding_request"


def local_state_of(push: web_pb2.WebRequest):
    assert push.WhichOneof("request") == "update_local_state_request"
    return push.update_local_state_request.local_state


# --- Startup ---------------------------------------------------------------------------


def test_fresh_account_needs_onboarding(data_home):
    ctx = context_of(window_of(make_session()).headers)
    assert ctx.onboarding_required is True
    assert not ctx.HasField("num_onboarded_accounts")


def test_onboarded_account_skips_onboarding_after_restart(data_home):
    make_session().complete_onboarding()
    ctx = context_of(window_of(make_session()).headers)
    assert ctx.onboarding_required is False
    assert ctx.num_onboarded_accounts == 1


def test_new_account_on_an_install_with_an_onboarded_one(data_home):
    make_session(email="first@example.com").complete_onboarding()
    s = make_session(email="second@example.com")
    ctx = context_of(window_of(s).headers)
    assert ctx.onboarding_required is True
    assert ctx.num_onboarded_accounts == 1
    assert s.web_state.local_state().accounts_info.num_onboarded_accounts == 1


def test_window_gets_the_session_wiring(data_home):
    s = make_session()
    w = window_of(s)
    assert w.initial == s.web_state.initial_requests
    assert w.on_request == s.handle
    assert w.lang == "en"
    assert w.data_dir == Path("/unused")


def test_instance_id_is_the_persistent_one(data_home):
    s = make_session()
    assert s.web_state.instance_id == state.load().accounts[EMAIL].instance_id
    assert make_session().web_state.instance_id == s.web_state.instance_id


def test_headers_carry_the_token_and_context(data_home):
    names = [name for name, _ in window_of(make_session()).headers]
    assert names == [b"authorization", b"battlestar-client-context"]
    assert dict(window_of(make_session()).headers)[b"authorization"].startswith(b"Bearer token-")


@pytest.mark.parametrize("arch", ["x86_64", "aarch64"])
def test_header_and_local_state_agree_on_houdini(data_home, arch):
    s = make_session(arch)
    ctx = context_of(window_of(s).headers)
    assert (
        ctx.supports_houdini == s.web_state.local_state().system_compatibility_info.supports_houdini
    )


def test_header_and_local_state_agree_on_performance(data_home):
    s = make_session()
    ctx = context_of(window_of(s).headers)
    local = s.web_state.local_state().system_performance_info
    assert ctx.encoded_performance_characteristics == local.encoded_performance_characteristics


# --- Onboarding completion -------------------------------------------------------------


def test_onboarding_is_persisted(data_home):
    make_session().handle(request(ONBOARDING))
    assert state.load().accounts[EMAIL].onboarded is True


def test_onboarding_keeps_the_instance_id(data_home):
    s = make_session()
    instance_id = s.web_state.instance_id
    s.handle(request(ONBOARDING))
    assert state.load().accounts[EMAIL] == Account(instance_id, onboarded=True)


def test_onboarding_swaps_headers(data_home):
    s = make_session()
    s.handle(request(ONBOARDING))
    w = window_of(s)
    assert len(w.header_history) == 2
    ctx = context_of(w.headers)
    assert ctx.onboarding_required is False
    assert ctx.num_onboarded_accounts == 1


def test_new_headers_get_a_current_token(data_home):
    s = make_session()
    s.handle(request(ONBOARDING))
    assert dict(window_of(s).headers)[b"authorization"] == b"Bearer token-2"


def test_new_headers_change_only_onboarding_fields(data_home):
    s = make_session()
    before = context_of(window_of(s).headers)
    s.handle(request(ONBOARDING))
    after = context_of(window_of(s).headers)
    before.onboarding_required = False
    before.num_onboarded_accounts = 1
    assert after == before


def test_onboarding_pushes_local_state_with_the_count(data_home):
    s = make_session()
    s.handle(request(ONBOARDING))
    [push] = window_of(s).pushes
    assert local_state_of(push).accounts_info.num_onboarded_accounts == 1
    assert local_state_of(push) == s.web_state.local_state()


def test_headers_are_swapped_before_the_push(data_home):
    # The page navigates right after sending the request: the header must already be new.
    s = make_session()
    w = window_of(s)
    order = []
    w.set_headers = lambda h: order.append("headers")  # type: ignore[method-assign]
    w.push = lambda r: order.append("push")  # type: ignore[method-assign]
    s.handle(request(ONBOARDING))
    assert order == ["headers", "push"]


def test_handlers_registering_afterwards_get_the_new_count(data_home):
    # The navigation to the homepage reloads the page, which registers again.
    s = make_session()
    s.handle(request(ONBOARDING))
    local = window_of(s).initial()[1].update_local_state_request.local_state
    assert local.accounts_info.num_onboarded_accounts == 1


def test_count_includes_other_accounts(data_home):
    state.save(State(accounts={"other@example.com": Account("x", onboarded=True)}))
    s = make_session()
    s.handle(request(ONBOARDING))
    assert context_of(window_of(s).headers).num_onboarded_accounts == 2
    assert local_state_of(window_of(s).pushes[0]).accounts_info.num_onboarded_accounts == 2


def test_onboarding_twice_is_harmless(data_home):
    s = make_session()
    s.handle(request(ONBOARDING))
    s.handle(request(ONBOARDING))
    assert state.load().onboarded_accounts == 1
    assert context_of(window_of(s).headers).num_onboarded_accounts == 1


# --- Other requests --------------------------------------------------------------------


@pytest.mark.parametrize(
    "kind",
    [
        "user_interaction_request",
        "login_request",
        "change_user_settings_request",
        "show_dev_tools_request",
    ],
)
def test_other_requests_do_not_raise_or_change_anything(data_home, kind):
    s = make_session()
    s.handle(request(kind))
    w = window_of(s)
    assert len(w.header_history) == 1
    assert w.pushes == []
    assert state.load().accounts[EMAIL].onboarded is False


# --- Android's readiness ---------------------------------------------------------------

DEVICE_ID = 1234567890123456789


def android(
    session: Session = Session.RUNNING,
    connected: bool = True,
    device_id: int = DEVICE_ID,
    email: str | None = EMAIL,
    boot: int = 0,
    arm_translation: bool | None = None,
) -> AndroidState:
    user = None
    if connected:
        user = ipc_pb2.AndroidUserState()
        user.phonesky_readiness_state.device_id = device_id
        user.android_accounts.SetInParent()
        if email:
            user.android_accounts.accounts.add(
                account_email=email, auth_status="Ok", battlestar_consistency_token="token"
            )
    return AndroidState(
        connected, user, None, session=session, boot=boot, arm_translation=arm_translation
    )


def android_of(push: web_pb2.WebRequest):
    ls = local_state_of(push)
    emulator = ls.system_compatibility_info.emulator_info
    return (
        ls.android_device_info.device_id,
        ls.android_device_info.battlestar_consistency_token,
        emulator.initializing,
        emulator.initialization_progress,
    )


def test_the_feed_is_made_with_the_sessions_handler_but_not_started(data_home):
    s = make_session()
    assert isinstance(s.android, FakeFeed)
    assert s.android.on_state == s.on_android_state
    assert not s.android.started  # the store command starts it, once the window shows


def test_android_ready_is_pushed(data_home):
    s = make_session()
    s.on_android_state(android())
    (push,) = window_of(s).pushes
    assert android_of(push) == (str(DEVICE_ID), "token", False, 100)


def test_android_starting_is_pushed_as_initializing(data_home):
    s = make_session()
    s.on_android_state(android(Session.STARTING, connected=False))
    (push,) = window_of(s).pushes
    assert android_of(push) == ("", "", True, 0)


def test_the_boot_moves_the_bar(data_home):
    s = make_session()
    for boot in (17, 60, 94):
        s.on_android_state(android(connected=False, boot=boot))
    assert [android_of(p)[3] for p in window_of(s).pushes] == [17, 50, 75]


def test_a_device_id_without_the_account_is_pushed_still_initializing(data_home):
    s = make_session()
    s.on_android_state(android(email=None))
    (push,) = window_of(s).pushes
    assert android_of(push) == (str(DEVICE_ID), "", True, 90)


def test_nothing_new_is_not_pushed(data_home):
    """PCS's state changes often (installs, tasks); the page hears only what it shows."""
    s = make_session()
    s.on_android_state(android())
    s.on_android_state(android())
    assert len(window_of(s).pushes) == 1


def test_nothing_running_at_startup_is_not_pushed(data_home):
    s = make_session()
    s.on_android_state(AndroidState(False, None, None))
    assert window_of(s).pushes == []  # what the page already has


def test_pcs_leaving_is_not_ready_but_the_bar_stays(data_home):
    s = make_session()
    s.on_android_state(android())
    s.on_android_state(android(connected=False, boot=94))
    assert android_of(window_of(s).pushes[-1]) == ("", "", True, 100)


def test_the_session_stopping_clears_everything(data_home):
    s = make_session()
    s.on_android_state(android())
    s.on_android_state(android(Session.STOPPED, connected=False))
    assert android_of(window_of(s).pushes[-1]) == ("", "", False, 0)


def test_a_new_session_starts_the_bar_again(data_home):
    s = make_session()
    s.on_android_state(android())
    s.on_android_state(android(Session.STARTING, connected=False))
    s.on_android_state(android(connected=False, boot=17))
    assert [android_of(p)[3] for p in window_of(s).pushes] == [100, 0, 17]


def test_a_reloaded_page_gets_the_current_readiness(data_home):
    s = make_session()
    s.on_android_state(android())
    initial = window_of(s).initial()
    assert android_of(initial[1]) == (str(DEVICE_ID), "token", False, 100)


def test_another_accounts_token_isnt_the_stores(data_home):
    s = make_session()
    s.on_android_state(android(email="someone@example.com"))
    assert android_of(window_of(s).pushes[-1]) == (str(DEVICE_ID), "", True, 100)


# --- loading the page once Android's network has settled -------------------------------


def test_the_page_isnt_loaded_at_startup(data_home):
    assert window_of(make_session()).loads == 0


def test_the_page_waits_while_waydroid_starts(data_home):
    s = make_session()
    s.on_android_state(android(Session.STARTING, connected=False))
    assert window_of(s).loads == 0


@pytest.mark.parametrize(
    "state",
    [
        android(Session.RUNNING, connected=False),
        android(Session.STOPPED, connected=False),
        android(Session.FAILED, connected=False),
        AndroidState(False, None, None),
    ],
    ids=["running", "stopped", "failed", "no-daemon"],
)
def test_the_page_loads_once_theres_nothing_to_wait_for(data_home, state):
    s = make_session()
    s.on_android_state(state)
    assert window_of(s).loads == 1


def test_load_page_is_the_fallback(data_home):
    s = make_session()
    s.load_page()
    assert window_of(s).loads == 1


# --- ARM translation -------------------------------------------------------------------


def houdini_of(s: StoreSession) -> tuple[bool, bool]:
    """supports_houdini as the header says it, and as the last LocalState push says it."""
    header = context_of(window_of(s).headers).supports_houdini
    pushed = local_state_of(window_of(s).pushes[-1]).system_compatibility_info.supports_houdini
    return header, pushed


def test_android_with_translation_turns_houdini_on(data_home):
    s = make_session()
    s.on_android_state(android(arm_translation=True))
    assert houdini_of(s) == (True, True)
    assert s.web_state.local_state().system_compatibility_info.supports_houdini


def test_the_header_is_swapped_before_the_push(data_home):
    s = make_session()
    s.on_android_state(android(arm_translation=True))
    assert len(window_of(s).header_history) == 2
    assert len(window_of(s).pushes) == 1  # one push carries readiness and houdini together


def test_translation_alone_is_pushed(data_home):
    """Same readiness, but houdini changed: the page must hear it."""
    s = make_session()
    s.on_android_state(android())
    s.on_android_state(android(arm_translation=True))
    assert len(window_of(s).pushes) == 2
    assert houdini_of(s) == (True, True)


def test_android_without_translation_turns_houdini_off(data_home):
    s = make_session(arm_translation=True)
    assert context_of(window_of(s).headers).supports_houdini
    s.on_android_state(android(arm_translation=False))
    assert houdini_of(s) == (False, False)


def test_not_known_yet_changes_nothing(data_home):
    s = make_session(arm_translation=True)
    s.on_android_state(android(arm_translation=None))
    assert len(window_of(s).header_history) == 2  # the device, once
    assert state.load().arm_translation is None  # nothing new to remember


def test_what_android_said_is_remembered(data_home):
    s = make_session()
    s.on_android_state(android(arm_translation=True))
    assert state.load().arm_translation is True
    s.on_android_state(android(arm_translation=False))
    assert state.load().arm_translation is False


def test_the_same_answer_changes_nothing(data_home):
    s = make_session(arm_translation=True)
    s.on_android_state(android(arm_translation=True))
    s.on_android_state(android(arm_translation=True))
    assert len(window_of(s).header_history) == 2  # the device, once


def test_an_arm_host_needs_no_translation(data_home):
    s = make_session("aarch64")
    s.on_android_state(android(arm_translation=False))
    assert len(window_of(s).header_history) == 2  # the device, once
    assert context_of(window_of(s).headers).supports_houdini


# --- Installs --------------------------------------------------------------------------

GAME = "com.ludo.king"


def install_request(package: str = GAME, **kw) -> desktop_pb2.DesktopRequest:
    fields = {
        "package_name": package,
        "platform": desktop_pb2.PLATFORM_ANDROID,
        "acquisition_token": "acq",
        "attempt_free_purchase": True,
    }
    fields.update(kw)
    req = desktop_pb2.DesktopRequest()
    req.install_game_request.CopyFrom(desktop_pb2.InstallGameRequest(**fields))
    return req


def cancel_request(package: str = GAME) -> desktop_pb2.DesktopRequest:
    req = desktop_pb2.DesktopRequest()
    req.cancel_install_request.package_name = package
    req.cancel_install_request.platform = desktop_pb2.PLATFORM_ANDROID
    return req


def installer_of(s: StoreSession) -> FakeInstaller:
    return s.installer  # type: ignore[return-value]


def library_pushes(s: StoreSession) -> list:
    return [
        p.update_library_state_request.library_state
        for p in window_of(s).pushes
        if p.WhichOneof("request") == "update_library_state_request"
    ]


def games_of(library_state, instance_id: str) -> dict[str, str]:
    games = library_state.libraries[instance_id].local_games
    return {
        g.game_id.android_package_name: local_state_pb2.Lifecycle.LifecycleState.Name(
            g.lifecycle.state
        )
        for g in games
    }


def last_games(s: StoreSession) -> dict[str, str]:
    return games_of(library_pushes(s)[-1], s.web_state.instance_id)


def with_sessions(*sessions, apps=None, **kw) -> AndroidState:
    base = android(**kw)
    assert base.user is not None
    base.user.android_install_sessions.install_sessions.extend(sessions)
    return AndroidState(
        base.connected, base.user, None, session=base.session, boot=base.boot, apps=apps
    )


def downloading(package: str = GAME, percent: int = 40) -> ipc_pb2.AndroidInstallSession:
    s = ipc_pb2.AndroidInstallSession(package_name=package)
    s.downloading.progress_percentage = percent
    s.downloading.finished_bytes = percent
    s.downloading.total_bytes = 100
    return s


def test_an_install_is_pending_at_once_and_sent_when_ready(data_home):
    s = make_session()
    s.on_android_state(android())  # ready
    s.handle(install_request())
    assert last_games(s) == {GAME: "PENDING"}
    assert installer_of(s).installs == [(GAME, EMAIL, "acq")]


def test_an_install_before_android_is_ready_waits(data_home):
    s = make_session()
    s.handle(install_request())
    assert last_games(s) == {GAME: "PENDING"}
    assert installer_of(s).installs == []
    s.on_android_state(android(session=Session.STARTING, connected=False))
    assert installer_of(s).installs == []
    s.on_android_state(android())  # ready now
    assert installer_of(s).installs == [(GAME, EMAIL, "acq")]
    s.on_android_state(android())
    assert len(installer_of(s).installs) == 1  # sent once


def test_a_pc_install_is_ignored(data_home):
    s = make_session()
    s.on_android_state(android())
    s.handle(install_request(platform=desktop_pb2.PLATFORM_PC, package_type=3))
    assert installer_of(s).installs == []
    assert library_pushes(s) == []


def test_progress_reaches_the_page(data_home):
    s = make_session()
    s.on_android_state(android())
    s.handle(install_request())
    s.on_android_state(with_sessions(downloading(percent=40)))
    assert last_games(s) == {GAME: "DOWNLOADING"}
    game = library_pushes(s)[-1].libraries[s.web_state.instance_id].local_games[0]
    assert game.lifecycle.download_progress_percentage == 40


def test_every_library_push_has_a_new_version(data_home):
    s = make_session()
    s.on_android_state(android())
    s.handle(install_request())
    s.on_android_state(with_sessions(downloading(percent=40)))
    s.on_android_state(with_sessions(downloading(percent=80)))
    versions = [lib.state_version for lib in library_pushes(s)]
    assert versions == sorted(set(versions)) and len(versions) == 3
    assert versions[0] > 1  # past the one the page got on registering
    lib = library_pushes(s)[-1]
    assert lib.libraries[s.web_state.instance_id].state_version == lib.state_version


def test_an_unchanged_library_isnt_pushed(data_home):
    s = make_session()
    s.on_android_state(with_sessions(downloading()))
    s.on_android_state(with_sessions(downloading()))
    assert len(library_pushes(s)) == 1


def test_the_library_is_the_foreground_instances(data_home):
    s = make_session()
    s.on_android_state(with_sessions(downloading()))
    lib = library_pushes(s)[-1]
    assert list(lib.libraries) == [s.web_state.instance_id]
    (instance,) = s.web_state.local_state().instance_info.instances
    assert instance.is_foreground and instance.instance_id == s.web_state.instance_id


def test_installed_when_android_lists_it(data_home):
    s = make_session()
    s.on_android_state(with_sessions(apps=(InstalledApp(GAME, 425, 1),)))
    assert last_games(s) == {GAME: "INSTALLED"}


def test_a_send_that_failed_shows_as_a_failure(data_home):
    s = make_session()
    s.on_android_state(android())
    s.handle(install_request())
    installer_of(s).on_failed(GAME)
    assert last_games(s) == {GAME: "INSTALL_FAILURE"}


def test_cancel_goes_to_pcs(data_home):
    s = make_session()
    s.on_android_state(android())
    s.handle(install_request())
    s.handle(cancel_request())
    assert installer_of(s).cancels == [GAME]


def test_cancel_before_android_is_ready_withdraws_it(data_home):
    s = make_session()
    s.handle(install_request())
    s.handle(cancel_request())
    assert installer_of(s).cancels == []
    assert last_games(s) == {}
    s.on_android_state(android())
    assert installer_of(s).installs == []


def test_the_page_gets_the_library_when_it_registers(data_home):
    s = make_session()
    s.on_android_state(with_sessions(downloading()))
    initial = s.web_state.initial_requests()[-1].update_library_state_request.library_state
    assert games_of(initial, s.web_state.instance_id) == {GAME: "DOWNLOADING"}
    assert initial.state_version == s.web_state.library_version


def test_installed_games_are_cached_for_the_next_start(data_home):
    s = make_session()
    s.on_android_state(with_sessions(apps=(InstalledApp(GAME, 425, 1),)))
    assert library.load_cache() == (InstalledApp(GAME, 425, 1),)
    again = make_session()  # Android not up yet
    initial = again.web_state.initial_requests()[-1].update_library_state_request.library_state
    assert games_of(initial, again.web_state.instance_id) == {GAME: "INSTALLED"}


def test_a_daemon_that_hasnt_read_the_games_keeps_the_cache(data_home):
    library.save_cache((InstalledApp(GAME, 425, 1),))
    s = make_session()
    s.on_android_state(android())  # apps None: not read yet
    assert library_pushes(s) == []  # nothing changed: still installed
    assert library.load_cache() == (InstalledApp(GAME, 425, 1),)


# --- Play ------------------------------------------------------------------------------


def launch_request(package: str = GAME) -> desktop_pb2.DesktopRequest:
    return request("launch_game_request", package)


def installed(running=None, **kw) -> AndroidState:
    base = android(**kw)
    return AndroidState(
        base.connected,
        base.user,
        None,
        session=base.session,
        apps=(InstalledApp(GAME, 425, 1),),
        running=running,
    )


def test_play_is_launching_at_once_and_goes_to_android(data_home):
    s = make_session()
    s.on_android_state(installed(running=()))
    s.handle(launch_request())
    assert last_games(s) == {GAME: "LAUNCHING"}
    assert installer_of(s).launches == [GAME]


def test_play_runs_the_game_at_the_native_resolution_of_the_stores_monitor(data_home):
    """The screen the store's window is on, in physical pixels; not the tier rules."""
    from recess.core.display import DisplaySettings, Size

    s = make_session()
    window_of(s).screen_value = FakeScreen()
    s.on_android_state(installed(running=()))
    s.handle(launch_request())
    assert installer_of(s).displays == [DisplaySettings(Size(3440, 1440), (Size(3440, 1440),))]


def test_play_without_a_screen_leaves_androids_size_alone(data_home):
    s = make_session()
    s.on_android_state(installed(running=()))
    s.handle(launch_request())
    assert installer_of(s).displays == [None]


def test_play_twice_launches_once(data_home):
    s = make_session()
    s.on_android_state(installed(running=()))
    s.handle(launch_request())
    s.handle(launch_request())
    assert installer_of(s).launches == [GAME]


def test_running_once_the_daemon_sees_its_process(data_home):
    s = make_session()
    s.on_android_state(installed(running=()))
    s.handle(launch_request())
    s.on_launch_ended(GAME, True)
    assert last_games(s) == {GAME: "LAUNCHING"}  # until the daemon's list has it
    s.on_android_state(installed(running=(GAME,)))
    assert last_games(s) == {GAME: "RUNNING"}
    s.on_android_state(installed(running=()))
    assert last_games(s) == {GAME: "INSTALLED"}


def test_a_launch_that_failed_is_installed_again(data_home):
    s = make_session()
    s.on_android_state(installed(running=()))
    s.handle(launch_request())
    s.on_launch_ended(GAME, False)
    assert last_games(s) == {GAME: "INSTALLED"}
    s.handle(launch_request())  # and Play works again
    assert installer_of(s).launches == [GAME, GAME]


def test_a_launch_that_hangs_gives_up_after_a_minute(data_home, monkeypatch):
    now = [library.LAUNCH_TIMEOUT_MS * 10]
    monkeypatch.setattr(session_module, "_now_ms", lambda: now[0])
    s = make_session()
    s.on_android_state(installed(running=()))
    s.handle(launch_request())
    now[0] += library.LAUNCH_TIMEOUT_MS + 1
    s.on_android_state(installed(running=()))
    assert last_games(s) == {GAME: "INSTALLED"}


def test_the_session_hands_the_installer_its_launch_callback(data_home):
    s = make_session()
    assert installer_of(s).on_launched == s.on_launch_ended


def test_play_works_again_after_a_launch_that_went_quiet(data_home, monkeypatch):
    """A game that started, then died before the daemon saw it: no state change ever clears
    the launch, but Play past the timeout launches again."""
    now = [library.LAUNCH_TIMEOUT_MS * 10]
    monkeypatch.setattr(session_module, "_now_ms", lambda: now[0])
    s = make_session()
    s.on_android_state(installed(running=()))
    s.handle(launch_request())
    s.on_launch_ended(GAME, True)
    now[0] += library.LAUNCH_TIMEOUT_MS + 1
    s.handle(launch_request())  # no daemon state in between
    assert installer_of(s).launches == [GAME, GAME]
    assert last_games(s) == {GAME: "LAUNCHING"}


# --- Updates and uninstalls ------------------------------------------------------------


LUDO = InstalledApp(GAME, 425, 1_700_000_000_000)
UPDATE = "update_game_request"
UNINSTALL = "uninstall_game_request"


@pytest.fixture
def timers(data_home, monkeypatch) -> list:
    """What the session would do later: (ms, call)."""
    later: list = []

    class Timer:
        @staticmethod
        def singleShot(ms, call):
            later.append((ms, call))

    monkeypatch.setattr(session_module, "QTimer", Timer)
    return later


def with_game(**kw) -> StoreSession:
    s = make_session()
    s.on_android_state(with_sessions(apps=(LUDO,), **kw))
    return s


def test_an_update_is_pending_and_sent(timers):
    s = with_game()
    s.handle(request(UPDATE, GAME))
    assert last_games(s) == {GAME: "UPDATE_PENDING"}
    assert installer_of(s).updates == [(GAME, EMAIL, False)]


def test_updating_a_running_game_says_it_runs(timers):
    s = with_game()
    s.library.running = (GAME,)
    s.handle(request(UPDATE, GAME))
    assert installer_of(s).updates == [(GAME, EMAIL, True)]


def test_an_update_nothing_comes_of_ends(timers):
    s = with_game()
    s.handle(request(UPDATE, GAME))
    [(ms, expire)] = timers
    assert ms == session_module.NO_ANSWER_MS
    expire()
    assert last_games(s) == {GAME: "INSTALLED"}


def test_an_update_under_way_doesnt_end(timers):
    s = with_game()
    s.handle(request(UPDATE, GAME))
    s.on_android_state(with_sessions(downloading(), apps=(LUDO,)))
    timers[0][1]()
    assert last_games(s) == {GAME: "UPDATE_DOWNLOADING"}


def test_an_uninstall_runs_until_the_game_is_gone(timers):
    s = with_game()
    s.handle(request(UNINSTALL, GAME))
    assert last_games(s) == {GAME: "UNINSTALLING"}
    assert installer_of(s).uninstalls == [GAME]
    s.on_android_state(with_sessions(apps=()))
    assert last_games(s) == {}
    pushes = len(library_pushes(s))
    timers[0][1]()  # too late to matter
    assert len(library_pushes(s)) == pushes


def test_a_failed_or_unanswered_uninstall_shows_the_game_again(timers):
    s = with_game()
    s.handle(request(UNINSTALL, GAME))
    installer_of(s).on_uninstall_failed(GAME)
    assert last_games(s) == {GAME: "INSTALLED"}
    s.handle(request(UNINSTALL, GAME))
    timers[-1][1]()
    assert last_games(s) == {GAME: "INSTALLED"}


@pytest.mark.parametrize("kind", [UPDATE, UNINSTALL])
def test_a_game_that_isnt_installed_is_left_alone(timers, kind):
    s = with_game()
    s.handle(request(kind, "com.other"))
    assert installer_of(s).updates == [] and installer_of(s).uninstalls == []


def test_uninstalling_a_pc_game_is_ignored(timers):
    s = with_game()
    req = request(UNINSTALL, GAME)
    req.uninstall_game_request.platform = desktop_pb2.PLATFORM_PC
    s.handle(req)
    assert installer_of(s).uninstalls == []


def test_the_latest_request_before_android_is_ready_counts(timers):
    library.save_cache((LUDO,))
    s = make_session()
    s.handle(request(UPDATE, GAME))
    s.handle(request(UNINSTALL, GAME))
    assert last_games(s) == {GAME: "UNINSTALLING"}
    assert installer_of(s).uninstalls == []
    s.on_android_state(with_sessions(apps=(LUDO,)))
    s.on_android_state(with_sessions(apps=(LUDO,)))
    assert installer_of(s).uninstalls == [GAME]  # once
    assert installer_of(s).updates == []


def test_a_new_token_reaches_the_window(data_home):
    s = make_session()
    s.on_new_token()
    assert dict(window_of(s).headers)[b"authorization"] == b"Bearer token-2"


# --- The header's device ---------------------------------------------------------------


def test_the_header_carries_the_device_once_android_is_ready(data_home):
    """Without it the store never offers an update."""
    s = make_session()
    ctx = context_of(window_of(s).headers)
    assert not ctx.HasField("android_id") and not ctx.HasField("battlestar_consistency_token")
    s.on_android_state(android())
    ctx = context_of(window_of(s).headers)
    assert (ctx.android_id, ctx.battlestar_consistency_token) == (DEVICE_ID, "token")
    s.on_android_state(android(session=Session.STOPPED, connected=False))
    ctx = context_of(window_of(s).headers)
    assert not ctx.HasField("android_id") and not ctx.HasField("battlestar_consistency_token")


def test_the_device_is_in_the_header_before_the_page_hears_of_it(data_home):
    s = make_session()
    w, order = window_of(s), []
    w.set_headers = lambda h: order.append("headers")  # type: ignore[method-assign]
    w.push = lambda r: order.append("push")  # type: ignore[method-assign]
    s.on_android_state(android())
    assert order == ["headers", "push"]


def test_boot_progress_leaves_the_header_alone(data_home):
    s = make_session()
    s.on_android_state(android(connected=False, boot=10))
    s.on_android_state(android(connected=False, boot=50))
    assert len(window_of(s).header_history) == 1
