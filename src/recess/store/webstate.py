"""The WebRequests the host pushes to the store page. Each builder returns one WebRequest with
its oneof set.
"""

import logging

from recess import constants
from recess.core.machine import MachineInfo
from recess.core.tier import Tier, memory_tier
from recess.host.readiness import Readiness
from recess.proto.defs.play.games.battlestar.client.v1.proto.local_state_pb2 import (
    HypervisorInfo,
    LocalGame,
    LocalState,
    SystemCompatibilityInfo,
    VirtualizationInfo,
)
from recess.proto.defs.play.games.battlestar.client.v1.proto.web_pb2 import (
    WebRequest,
)
from recess.proto.defs.play.games.battlestar.shared.v1.proto import shared_pb2
from recess.store.context import encoded_performance_characteristics

log = logging.getLogger(__name__)

# Tier -> LocalState's enum (numbers 1/200/300/400, like the header's field 10; Tier uses 1-4).
LOCAL_STATE_TIER = {
    Tier.UNSUPPORTED: SystemCompatibilityInfo.UNSUPPORTED,
    Tier.SILVER: SystemCompatibilityInfo.SILVER,
    Tier.GOLD: SystemCompatibilityInfo.GOLD,
    Tier.DIAMOND: SystemCompatibilityInfo.DIAMOND,
}


def user_settings_request() -> WebRequest:
    """Game and client auto-update both on."""
    return WebRequest(
        user_settings_state=shared_pb2.UserSettingsState(
            game_auto_update_enabled=True,
            battlestar_auto_update_enabled=True,
        ),
    )


def local_state_request(local_state: LocalState) -> WebRequest:
    req = WebRequest()
    req.update_local_state_request.local_state.CopyFrom(local_state)
    return req


def notification_settings_request() -> WebRequest:
    """Every notification category enabled."""
    req = WebRequest()
    update = req.update_notification_settings_state_request
    settings = update.notification_settings_state.notification_setting
    for category in shared_pb2.NotificationCategory.values():
        if category == shared_pb2.NOTIFICATION_CATEGORY_UNKNOWN:
            continue
        settings.add(
            category=category,
            setting_state=shared_pb2.NOTIFICATION_SETTING_STATE_ENABLED,
        )
    update.is_windows_notification_setting_enabled = True
    return req


def library_state_request(
    instance_id: str, version: int, games: list[LocalGame] | None = None
) -> WebRequest:
    """The games of `instance_id`, which must be the foreground instance, or the page ignores
    them. `version` must go up with every push."""
    req = WebRequest()
    library = req.update_library_state_request.library_state
    library.state_version = version
    instance = library.libraries[instance_id]
    instance.state_version = version
    instance.local_games.extend(games or [])
    return req


def initial_requests(
    local_state: LocalState,
    instance_id: str,
    library_version: int,
    games: list[LocalGame] | None = None,
) -> list[WebRequest]:
    """What the page gets when it registers a handler, in this order."""
    return [
        user_settings_request(),
        local_state_request(local_state),
        notification_settings_request(),
        library_state_request(instance_id, library_version, games),
    ]


class WebState:
    def __init__(
        self,
        email: str,
        instance_id: str,
        machine_info: MachineInfo,
        tier: Tier,
        houdini_support: bool,
        onboarded_accounts: int = 0,
    ):
        self.email = email
        self.instance_id = instance_id
        self.machine = machine_info
        self.tier = tier
        self.library_version = 1
        self.onboarded_accounts = onboarded_accounts
        self.houdini_support = houdini_support
        self.android = Readiness()  # until the daemon says otherwise: not running
        self.games: list[LocalGame] = []  # the library

    def local_state(self) -> LocalState:
        ls = LocalState()

        ls.instance_info.instances.add(
            email=self.email,
            instance_id=self.instance_id,
            is_foreground=True,
        )

        compat = ls.system_compatibility_info
        compat.emulator_info.system_configured = True
        compat.hypervisor_info.state = HypervisorInfo.ENABLED
        if self.tier != Tier.UNKNOWN:
            compat.machine_tier = LOCAL_STATE_TIER[self.tier]
        compat.has_enough_cpu_cores = self.machine.cpu.physical_cores >= 4
        compat.has_enough_ram = memory_tier(self.machine.installed_memory_mb) == Tier.DIAMOND
        compat.virtualization_info.state = VirtualizationInfo.VIRTUALIZATION_STATE_ENABLED
        compat.supports_houdini = self.houdini_support
        match self.machine.cpu.vendor:
            case "GenuineIntel":
                cpu_manufacturer = SystemCompatibilityInfo.CPU_MANUFACTURER_INTEL
            case "AuthenticAMD":
                cpu_manufacturer = SystemCompatibilityInfo.CPU_MANUFACTURER_AMD
            case _:
                cpu_manufacturer = SystemCompatibilityInfo.CPU_MANUFACTURER_UNKNOWN
        compat.cpu_manufacturer = cpu_manufacturer

        experiment = ls.local_experiment_info
        experiment.dynasty_enabled = True
        experiment.features.features.append(shared_pb2.BattlestarFeatures.MULTI_ACCOUNT)

        install_info = ls.installation_info
        install_info.emulator_installation_info.installed.SetInParent()
        install_info.gds_version = constants.GDS_VERSION

        performance_info = ls.system_performance_info
        performance_info.encoded_performance_characteristics = encoded_performance_characteristics(
            self.machine, self.tier
        )

        ls.accounts_info.SetInParent()
        ls.accounts_info.num_onboarded_accounts = self.onboarded_accounts
        ls.android_device_info.SetInParent()
        ls.android_device_info.device_id = self.android.device_id
        ls.android_device_info.battlestar_consistency_token = self.android.consistency_token
        compat.emulator_info.initializing = self.android.initializing
        compat.emulator_info.initialization_progress = self.android.progress
        ls.device_id_info.SetInParent()
        ls.restart_info.SetInParent()

        return ls

    def initial_requests(self) -> list[WebRequest]:
        return initial_requests(
            self.local_state(),
            self.instance_id,
            self.library_version,
            self.games,
        )

    def library_request(self) -> WebRequest:
        return library_state_request(self.instance_id, self.library_version, self.games)
