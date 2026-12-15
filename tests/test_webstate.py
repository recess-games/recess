"""The WebRequests pushed to the store page."""

import json

import pytest

from recess import constants
from recess.core.machine import CpuInfo, MachineInfo, has_houdini
from recess.core.tier import Tier
from recess.host.readiness import Readiness
from recess.proto import from_jspb, to_jspb
from recess.proto.defs.play.games.battlestar.client.v1.proto.local_state_pb2 import (
    HypervisorInfo,
    LocalState,
    SystemCompatibilityInfo,
    VirtualizationInfo,
)
from recess.proto.defs.play.games.battlestar.client.v1.proto.web_pb2 import (
    WebRequest,
)
from recess.proto.defs.play.games.battlestar.shared.v1.proto import shared_pb2
from recess.store.context import context_message
from recess.store.webstate import (
    WebState,
    initial_requests,
    library_state_request,
    local_state_request,
    notification_settings_request,
    user_settings_request,
)

INSTANCE = "instance-1"


def sample_local_state() -> LocalState:
    state = LocalState()
    state.instance_info.instances.add(
        email="me@example.com", instance_id=INSTANCE, is_foreground=True
    )
    state.accounts_info.num_onboarded_accounts = 1
    return state


def through_page(req: WebRequest) -> WebRequest:
    """What the page decodes from the JSON text the bridge sends."""
    text = json.dumps(to_jspb(req), separators=(",", ":"))
    return from_jspb(json.loads(text), WebRequest)


# --- user_settings_state -----------------------------------------------------------


def test_user_settings_sets_its_oneof():
    assert user_settings_request().WhichOneof("request") == "user_settings_state"


def test_user_settings_auto_updates_on():
    settings = user_settings_request().user_settings_state
    assert settings.game_auto_update_enabled is True
    assert settings.battlestar_auto_update_enabled is True


def test_user_settings_wire_form():
    # WebRequest field 7; inside, fields 2 and 4.
    assert to_jspb(user_settings_request()) == [None] * 6 + [[None, True, None, True]]


# --- update_local_state_request ----------------------------------------------------


def test_local_state_sets_its_oneof():
    req = local_state_request(sample_local_state())
    assert req.WhichOneof("request") == "update_local_state_request"


def test_local_state_is_carried_whole():
    state = sample_local_state()
    assert local_state_request(state).update_local_state_request.local_state == state


def test_local_state_is_copied():
    state = sample_local_state()
    req = local_state_request(state)
    state.accounts_info.num_onboarded_accounts = 5
    assert req.update_local_state_request.local_state.accounts_info.num_onboarded_accounts == 1


def test_empty_local_state_still_sets_the_oneof():
    # An empty LocalState must still be a LocalState push.
    req = local_state_request(LocalState())
    assert req.WhichOneof("request") == "update_local_state_request"
    assert to_jspb(req) == [None] * 4 + [[[]]]


# --- update_notification_settings_state_request ------------------------------------


def test_notification_settings_sets_its_oneof():
    req = notification_settings_request()
    assert req.WhichOneof("request") == "update_notification_settings_state_request"


def test_every_known_category_enabled_once():
    update = notification_settings_request().update_notification_settings_state_request
    settings = update.notification_settings_state.notification_setting
    known = [v for v in shared_pb2.NotificationCategory.values() if v != 0]
    assert sorted(s.category for s in settings) == sorted(known)
    assert {s.setting_state for s in settings} == {shared_pb2.NOTIFICATION_SETTING_STATE_ENABLED}


def test_unknown_category_not_listed():
    update = notification_settings_request().update_notification_settings_state_request
    categories = [s.category for s in update.notification_settings_state.notification_setting]
    assert shared_pb2.NOTIFICATION_CATEGORY_UNKNOWN not in categories


def test_category_and_state_are_explicitly_set():
    # Both fields are proto3 `optional`: they must be present on the wire, not defaulted.
    update = notification_settings_request().update_notification_settings_state_request
    for setting in update.notification_settings_state.notification_setting:
        assert setting.HasField("category")
        assert setting.HasField("setting_state")


def test_windows_notification_switch_reported_on():
    update = notification_settings_request().update_notification_settings_state_request
    assert update.HasField("is_windows_notification_setting_enabled")
    assert update.is_windows_notification_setting_enabled is True


def test_notification_settings_wire_form():
    pairs = [[c, 1] for c in range(1, 6)]
    assert to_jspb(notification_settings_request()) == [None] * 9 + [[[pairs], True]]


# --- update_library_state_request --------------------------------------------------


def test_library_sets_its_oneof():
    req = library_state_request(INSTANCE, 1)
    assert req.WhichOneof("request") == "update_library_state_request"


def test_library_has_one_entry_for_the_instance():
    library = library_state_request(INSTANCE, 1).update_library_state_request.library_state
    assert list(library.libraries) == [INSTANCE]


def test_library_has_no_games_yet():
    library = library_state_request(INSTANCE, 1).update_library_state_request.library_state
    assert len(library.libraries[INSTANCE].local_games) == 0


@pytest.mark.parametrize("version", [1, 2, 41])
def test_library_version_on_library_and_entry(version):
    library = library_state_request(INSTANCE, version).update_library_state_request.library_state
    assert library.state_version == version
    assert library.libraries[INSTANCE].state_version == version


def test_library_wire_form():
    assert to_jspb(library_state_request("abc", 1)) == [None] * 10 + [[[[["abc", [None, 1]]], 1]]]


# --- initial_requests --------------------------------------------------------------


def test_initial_requests_in_client_order():
    reqs = initial_requests(sample_local_state(), INSTANCE, 1)
    assert [r.WhichOneof("request") for r in reqs] == [
        "user_settings_state",
        "update_local_state_request",
        "update_notification_settings_state_request",
        "update_library_state_request",
    ]


def test_session_invariants_telemetry_is_not_sent():
    reqs = initial_requests(sample_local_state(), INSTANCE, 1)
    assert all(r.WhichOneof("request") != "update_session_invariants_request" for r in reqs)


def test_initial_requests_use_the_given_values():
    state = sample_local_state()
    _, local, _, library = initial_requests(state, INSTANCE, 7)
    assert local.update_local_state_request.local_state == state
    lib = library.update_library_state_request.library_state
    assert lib.state_version == 7
    assert list(lib.libraries) == [INSTANCE]


def test_library_instance_matches_foreground_instance():
    # The page shows only the foreground instance's library.
    _, local, _, library = initial_requests(sample_local_state(), INSTANCE, 1)
    instances = local.update_local_state_request.local_state.instance_info.instances
    foreground = [i.instance_id for i in instances if i.is_foreground]
    assert list(library.update_library_state_request.library_state.libraries) == foreground


def test_each_request_sets_exactly_one_oneof_and_survives_the_page():
    for req in initial_requests(sample_local_state(), INSTANCE, 1):
        assert req.WhichOneof("request") is not None
        assert len(req.ListFields()) == 1
        assert through_page(req) == req


def test_each_call_builds_new_messages():
    first = initial_requests(sample_local_state(), INSTANCE, 1)
    second = initial_requests(sample_local_state(), INSTANCE, 1)
    assert first == second
    assert all(a is not b for a, b in zip(first, second, strict=True))


# --- WebState ----------------------------------------------------------------------

EMAIL = "me@example.com"


def machine(
    vendor: str = "AuthenticAMD",
    physical: int = 6,
    logical: int = 12,
    arch: str = "x86_64",
    installed_mb: int | None = 16384,
) -> MachineInfo:
    return MachineInfo(
        cpu=CpuInfo(vendor=vendor, physical_cores=physical, logical_cores=logical),
        arch=arch,
        initial_clock_mhz=3600,
        max_clock_mhz=4400,
        memory_bytes=None,
        installed_memory_mb=installed_mb,
        vram_bytes=8 * 1024**3,
    )


def web_state(tier: Tier = Tier.GOLD, houdini_support: bool = False, **machine_args) -> WebState:
    return WebState(
        EMAIL,
        INSTANCE,
        machine_info=machine(**machine_args),
        tier=tier,
        houdini_support=houdini_support,
    )


def compat_of(web: WebState) -> SystemCompatibilityInfo:
    return web.local_state().system_compatibility_info


def test_web_state_local_state_has_one_foreground_instance():
    [instance] = web_state().local_state().instance_info.instances
    assert instance.email == EMAIL
    assert instance.instance_id == INSTANCE
    assert instance.is_foreground is True


def test_web_state_initial_requests_match_its_values():
    web = web_state()
    assert web.initial_requests() == initial_requests(web.local_state(), INSTANCE, 1)


def test_web_state_library_is_the_foreground_instance():
    _, local, _, library = web_state().initial_requests()
    [instance] = local.update_local_state_request.local_state.instance_info.instances
    libraries = library.update_library_state_request.library_state.libraries
    assert list(libraries) == [instance.instance_id]


def test_web_state_reflects_changes_on_the_next_call():
    web = web_state()
    web.library_version = 4
    library = web.initial_requests()[3].update_library_state_request.library_state
    assert library.state_version == 4


# --- LocalState: what keeps the page from warning ----------------------------------


def test_hypervisor_enabled_and_system_configured():
    # Anything but ENABLED shows virtualization/restart snackbars; while system_configured is
    # false, Install runs configureSystem instead of installing.
    compat = compat_of(web_state())
    assert compat.hypervisor_info.state == HypervisorInfo.ENABLED
    assert compat.emulator_info.system_configured is True


def test_android_not_initializing():
    # Until the daemon says otherwise: nothing running, nothing initializing.
    emulator = compat_of(web_state()).emulator_info
    assert emulator.initializing is False
    assert emulator.initialization_progress == 0


def test_virtualization_enabled():
    compat = compat_of(web_state())
    assert compat.HasField("virtualization_info")
    assert compat.virtualization_info.state == VirtualizationInfo.VIRTUALIZATION_STATE_ENABLED


@pytest.mark.parametrize(
    ("tier", "number"),
    [(Tier.UNSUPPORTED, 1), (Tier.SILVER, 200), (Tier.GOLD, 300), (Tier.DIAMOND, 400)],
)
def test_machine_tier_uses_200_300_400(tier, number):
    compat = compat_of(web_state(tier))
    assert compat.HasField("machine_tier")
    assert compat.machine_tier == number


def test_unknown_tier_is_absent():
    assert not compat_of(web_state(Tier.UNKNOWN)).HasField("machine_tier")


@pytest.mark.parametrize(("physical", "enough"), [(3, False), (4, True), (8, True)])
def test_enough_cpu_cores_counts_physical_cores(physical, enough):
    # Logical cores are generous on purpose: only physical ones count.
    compat = compat_of(web_state(physical=physical, logical=physical * 4))
    assert compat.has_enough_cpu_cores is enough


@pytest.mark.parametrize(
    ("installed_mb", "enough"), [(None, False), (4096, False), (8191, False), (8192, True)]
)
def test_enough_ram_from_installed_memory(installed_mb, enough):
    assert compat_of(web_state(installed_mb=installed_mb)).has_enough_ram is enough


@pytest.mark.parametrize(
    ("vendor", "manufacturer"),
    [
        ("GenuineIntel", SystemCompatibilityInfo.CPU_MANUFACTURER_INTEL),
        ("AuthenticAMD", SystemCompatibilityInfo.CPU_MANUFACTURER_AMD),
        ("", SystemCompatibilityInfo.CPU_MANUFACTURER_UNKNOWN),
        ("HygonGenuine", SystemCompatibilityInfo.CPU_MANUFACTURER_UNKNOWN),
    ],
)
def test_cpu_manufacturer(vendor, manufacturer):
    compat = compat_of(web_state(vendor=vendor))
    assert compat.HasField("cpu_manufacturer")  # sent even when unknown
    assert compat.cpu_manufacturer == manufacturer


@pytest.mark.parametrize("houdini", [False, True])
def test_houdini_always_sent(houdini):
    compat = compat_of(web_state(houdini_support=houdini))
    assert compat.HasField("supports_houdini")
    assert compat.supports_houdini is houdini


def test_houdini_is_what_it_is_given_not_derived_from_the_machine():
    # One source: the session passes the same value to the header and to WebState.
    assert compat_of(web_state(houdini_support=True, arch="x86_64")).supports_houdini is True
    assert compat_of(web_state(houdini_support=False, arch="aarch64")).supports_houdini is False


def test_experiments():
    experiment = web_state().local_state().local_experiment_info
    assert experiment.dynasty_enabled is True
    assert list(experiment.features.features) == [shared_pb2.BattlestarFeatures.MULTI_ACCOUNT]
    assert experiment.server_trigger_token == ""  # unknown how to obtain; the page works without


def test_emulator_installed_and_gds_version():
    info = web_state().local_state().installation_info
    assert info.emulator_installation_info.WhichOneof("status") == "installed"
    assert info.emulator_installation_info.installed.restart_required is False
    assert info.gds_version == constants.GDS_VERSION


def test_performance_characteristics_match_the_header():
    m = machine()
    web = WebState(EMAIL, INSTANCE, machine_info=m, tier=Tier.GOLD, houdini_support=False)
    header = context_message("windows-id", m, Tier.GOLD, has_houdini(m.arch, None))
    perf = web.local_state().system_performance_info.encoded_performance_characteristics
    assert perf
    assert perf == header.encoded_performance_characteristics


@pytest.mark.parametrize(
    "field", ["android_device_info", "device_id_info", "restart_info", "accounts_info"]
)
def test_sent_empty_like_the_official_client(field):
    ls = web_state().local_state()
    assert ls.HasField(field)
    assert to_jspb(getattr(ls, field)) == []


def test_not_onboarded_yet():
    assert web_state().local_state().accounts_info.num_onboarded_accounts == 0


@pytest.mark.parametrize("count", [1, 2])
def test_onboarded_accounts_counted(count):
    web = WebState(
        EMAIL,
        INSTANCE,
        machine_info=machine(),
        tier=Tier.GOLD,
        onboarded_accounts=count,
        houdini_support=False,
    )
    assert web.local_state().accounts_info.num_onboarded_accounts == count


def test_onboarded_count_change_shows_on_the_next_call():
    web = web_state()
    web.onboarded_accounts = 1
    local = web.initial_requests()[1].update_local_state_request.local_state
    assert local.accounts_info.num_onboarded_accounts == 1


def test_android_device_info_empty_until_android_is_ready():
    # A device id and consistency token mark Android ready.
    info = web_state().local_state().android_device_info
    assert info.device_id == ""
    assert info.battlestar_consistency_token == ""


def test_android_readiness_reaches_local_state():
    web = web_state()
    web.android = Readiness(
        device_id="1234567890123456789",
        consistency_token="token",
        initializing=False,
        progress=100,
    )
    ls = web.local_state()
    assert ls.android_device_info.device_id == "1234567890123456789"
    assert ls.android_device_info.battlestar_consistency_token == "token"
    assert ls.system_compatibility_info.emulator_info.initialization_progress == 100
    assert ls.system_compatibility_info.emulator_info.system_configured is True


def test_android_initializing_reaches_local_state():
    web = web_state()
    web.android = Readiness(initializing=True, progress=50)
    emulator = compat_of(web).emulator_info
    assert emulator.initializing is True
    assert emulator.initialization_progress == 50


def test_no_pc_id():
    # PC games only; we have no GDS.
    assert web_state().local_state().device_id_info.pc_id == ""


def test_top_level_fields_present():
    ls = web_state().local_state()
    present = {fd.name for fd, _ in ls.ListFields()}
    assert present == {
        "android_device_info",
        "system_compatibility_info",
        "local_experiment_info",
        "installation_info",
        "system_performance_info",
        "restart_info",
        "instance_info",
        "device_id_info",
        "accounts_info",
    }


def test_local_state_survives_the_page():
    ls = web_state().local_state()
    text = json.dumps(to_jspb(ls), separators=(",", ":"))
    assert from_jspb(json.loads(text), LocalState) == ls


def test_local_state_is_rebuilt_each_call():
    web = web_state()
    first = web.local_state()
    first.accounts_info.num_onboarded_accounts = 9
    assert web.local_state().accounts_info.num_onboarded_accounts == 0


def test_the_library_carries_its_games():
    from recess.proto.defs.play.games.battlestar.client.v1.proto.local_state_pb2 import (
        Lifecycle,
    )
    from recess.store.library import local_game

    games = [local_game("com.ludo.king", Lifecycle.DOWNLOADING)]
    lib = library_state_request("instance", 7, games).update_library_state_request.library_state
    assert lib.state_version == 7
    assert lib.libraries["instance"].state_version == 7
    assert [g.game_id.android_package_name for g in lib.libraries["instance"].local_games] == [
        "com.ludo.king"
    ]
