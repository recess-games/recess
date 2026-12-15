from recess.proto.defs.play.games.battlestar.shared.v1.proto import shared_pb2 as _shared_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class LocalState(_message.Message):
    __slots__ = ("local_game", "android_device_info", "system_compatibility_info", "local_experiment_info", "installation_info", "system_performance_info", "restart_info", "instance_info", "device_id_info", "accounts_info", "install_locations", "download_manager")
    LOCAL_GAME_FIELD_NUMBER: _ClassVar[int]
    ANDROID_DEVICE_INFO_FIELD_NUMBER: _ClassVar[int]
    SYSTEM_COMPATIBILITY_INFO_FIELD_NUMBER: _ClassVar[int]
    LOCAL_EXPERIMENT_INFO_FIELD_NUMBER: _ClassVar[int]
    INSTALLATION_INFO_FIELD_NUMBER: _ClassVar[int]
    SYSTEM_PERFORMANCE_INFO_FIELD_NUMBER: _ClassVar[int]
    RESTART_INFO_FIELD_NUMBER: _ClassVar[int]
    INSTANCE_INFO_FIELD_NUMBER: _ClassVar[int]
    DEVICE_ID_INFO_FIELD_NUMBER: _ClassVar[int]
    ACCOUNTS_INFO_FIELD_NUMBER: _ClassVar[int]
    INSTALL_LOCATIONS_FIELD_NUMBER: _ClassVar[int]
    DOWNLOAD_MANAGER_FIELD_NUMBER: _ClassVar[int]
    local_game: _containers.RepeatedCompositeFieldContainer[LocalGame]
    android_device_info: AndroidDeviceInfo
    system_compatibility_info: SystemCompatibilityInfo
    local_experiment_info: LocalExperimentInfo
    installation_info: InstallationInfo
    system_performance_info: SystemPerformanceInfo
    restart_info: RestartInfo
    instance_info: InstanceInfo
    device_id_info: DeviceIdInfo
    accounts_info: AccountsInfo
    install_locations: _containers.RepeatedCompositeFieldContainer[InstallLocation]
    download_manager: DownloadManager
    def __init__(self, local_game: _Optional[_Iterable[_Union[LocalGame, _Mapping]]] = ..., android_device_info: _Optional[_Union[AndroidDeviceInfo, _Mapping]] = ..., system_compatibility_info: _Optional[_Union[SystemCompatibilityInfo, _Mapping]] = ..., local_experiment_info: _Optional[_Union[LocalExperimentInfo, _Mapping]] = ..., installation_info: _Optional[_Union[InstallationInfo, _Mapping]] = ..., system_performance_info: _Optional[_Union[SystemPerformanceInfo, _Mapping]] = ..., restart_info: _Optional[_Union[RestartInfo, _Mapping]] = ..., instance_info: _Optional[_Union[InstanceInfo, _Mapping]] = ..., device_id_info: _Optional[_Union[DeviceIdInfo, _Mapping]] = ..., accounts_info: _Optional[_Union[AccountsInfo, _Mapping]] = ..., install_locations: _Optional[_Iterable[_Union[InstallLocation, _Mapping]]] = ..., download_manager: _Optional[_Union[DownloadManager, _Mapping]] = ...) -> None: ...

class LibraryState(_message.Message):
    __slots__ = ("libraries", "state_version")
    class LibrariesEntry(_message.Message):
        __slots__ = ("key", "value")
        KEY_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        key: str
        value: InstanceAppLibrary
        def __init__(self, key: _Optional[str] = ..., value: _Optional[_Union[InstanceAppLibrary, _Mapping]] = ...) -> None: ...
    LIBRARIES_FIELD_NUMBER: _ClassVar[int]
    STATE_VERSION_FIELD_NUMBER: _ClassVar[int]
    libraries: _containers.MessageMap[str, InstanceAppLibrary]
    state_version: int
    def __init__(self, libraries: _Optional[_Mapping[str, InstanceAppLibrary]] = ..., state_version: _Optional[int] = ...) -> None: ...

class InstanceAppLibrary(_message.Message):
    __slots__ = ("local_games", "state_version")
    LOCAL_GAMES_FIELD_NUMBER: _ClassVar[int]
    STATE_VERSION_FIELD_NUMBER: _ClassVar[int]
    local_games: _containers.RepeatedCompositeFieldContainer[LocalGame]
    state_version: int
    def __init__(self, local_games: _Optional[_Iterable[_Union[LocalGame, _Mapping]]] = ..., state_version: _Optional[int] = ...) -> None: ...

class DownloadManager(_message.Message):
    __slots__ = ("in_progress", "queued")
    IN_PROGRESS_FIELD_NUMBER: _ClassVar[int]
    QUEUED_FIELD_NUMBER: _ClassVar[int]
    in_progress: _containers.RepeatedCompositeFieldContainer[DownloadManagerEntry]
    queued: _containers.RepeatedCompositeFieldContainer[DownloadManagerEntry]
    def __init__(self, in_progress: _Optional[_Iterable[_Union[DownloadManagerEntry, _Mapping]]] = ..., queued: _Optional[_Iterable[_Union[DownloadManagerEntry, _Mapping]]] = ...) -> None: ...

class DownloadManagerEntry(_message.Message):
    __slots__ = ("instance_id", "game_id", "platform")
    INSTANCE_ID_FIELD_NUMBER: _ClassVar[int]
    GAME_ID_FIELD_NUMBER: _ClassVar[int]
    PLATFORM_FIELD_NUMBER: _ClassVar[int]
    instance_id: str
    game_id: GameId
    platform: LocalGame.Platform
    def __init__(self, instance_id: _Optional[str] = ..., game_id: _Optional[_Union[GameId, _Mapping]] = ..., platform: _Optional[_Union[LocalGame.Platform, str]] = ...) -> None: ...

class DeviceIdInfo(_message.Message):
    __slots__ = ("pc_id",)
    PC_ID_FIELD_NUMBER: _ClassVar[int]
    pc_id: str
    def __init__(self, pc_id: _Optional[str] = ...) -> None: ...

class InstanceInfo(_message.Message):
    __slots__ = ("instances",)
    INSTANCES_FIELD_NUMBER: _ClassVar[int]
    instances: _containers.RepeatedCompositeFieldContainer[Instance]
    def __init__(self, instances: _Optional[_Iterable[_Union[Instance, _Mapping]]] = ...) -> None: ...

class Instance(_message.Message):
    __slots__ = ("email", "display_name", "is_foreground", "profile", "instance_id")
    EMAIL_FIELD_NUMBER: _ClassVar[int]
    DISPLAY_NAME_FIELD_NUMBER: _ClassVar[int]
    IS_FOREGROUND_FIELD_NUMBER: _ClassVar[int]
    PROFILE_FIELD_NUMBER: _ClassVar[int]
    INSTANCE_ID_FIELD_NUMBER: _ClassVar[int]
    email: str
    display_name: str
    is_foreground: bool
    profile: PlayerInfo
    instance_id: str
    def __init__(self, email: _Optional[str] = ..., display_name: _Optional[str] = ..., is_foreground: _Optional[bool] = ..., profile: _Optional[_Union[PlayerInfo, _Mapping]] = ..., instance_id: _Optional[str] = ...) -> None: ...

class PlayerInfo(_message.Message):
    __slots__ = ("gamer_tag", "avatar_image_url")
    GAMER_TAG_FIELD_NUMBER: _ClassVar[int]
    AVATAR_IMAGE_URL_FIELD_NUMBER: _ClassVar[int]
    gamer_tag: str
    avatar_image_url: str
    def __init__(self, gamer_tag: _Optional[str] = ..., avatar_image_url: _Optional[str] = ...) -> None: ...

class AccountsInfo(_message.Message):
    __slots__ = ("num_onboarded_accounts",)
    NUM_ONBOARDED_ACCOUNTS_FIELD_NUMBER: _ClassVar[int]
    num_onboarded_accounts: int
    def __init__(self, num_onboarded_accounts: _Optional[int] = ...) -> None: ...

class SystemCompatibilityInfo(_message.Message):
    __slots__ = ("emulator_info", "hypervisor_info", "machine_tier", "has_enough_cpu_cores", "has_enough_ram", "has_virtualization_enabled", "supports_vulkan", "supports_houdini", "gpu_driver_update_nudge", "virtualization_info", "cpu_manufacturer")
    class MachineTier(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        TIER_UNKNOWN: _ClassVar[SystemCompatibilityInfo.MachineTier]
        UNSUPPORTED: _ClassVar[SystemCompatibilityInfo.MachineTier]
        SILVER: _ClassVar[SystemCompatibilityInfo.MachineTier]
        GOLD: _ClassVar[SystemCompatibilityInfo.MachineTier]
        DIAMOND: _ClassVar[SystemCompatibilityInfo.MachineTier]
    TIER_UNKNOWN: SystemCompatibilityInfo.MachineTier
    UNSUPPORTED: SystemCompatibilityInfo.MachineTier
    SILVER: SystemCompatibilityInfo.MachineTier
    GOLD: SystemCompatibilityInfo.MachineTier
    DIAMOND: SystemCompatibilityInfo.MachineTier
    class CpuManufacturer(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        CPU_MANUFACTURER_UNKNOWN: _ClassVar[SystemCompatibilityInfo.CpuManufacturer]
        CPU_MANUFACTURER_INTEL: _ClassVar[SystemCompatibilityInfo.CpuManufacturer]
        CPU_MANUFACTURER_AMD: _ClassVar[SystemCompatibilityInfo.CpuManufacturer]
    CPU_MANUFACTURER_UNKNOWN: SystemCompatibilityInfo.CpuManufacturer
    CPU_MANUFACTURER_INTEL: SystemCompatibilityInfo.CpuManufacturer
    CPU_MANUFACTURER_AMD: SystemCompatibilityInfo.CpuManufacturer
    class GpuDriverUpdateNudge(_message.Message):
        __slots__ = ("gpu_vendor", "gpu_name", "gpu_driver_version", "unique_id", "gpu_driver_nudge_type")
        class GpuDriverNudgeType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
            __slots__ = ()
            GPU_DRIVER_NUDGE_TYPE_UNKNOWN: _ClassVar[SystemCompatibilityInfo.GpuDriverUpdateNudge.GpuDriverNudgeType]
            GPU_DRIVER_NUDGE_TYPE_BLOCKS_VULKAN: _ClassVar[SystemCompatibilityInfo.GpuDriverUpdateNudge.GpuDriverNudgeType]
            GPU_DRIVER_NUDGE_TYPE_NEXUS_ELIGIBLE: _ClassVar[SystemCompatibilityInfo.GpuDriverUpdateNudge.GpuDriverNudgeType]
        GPU_DRIVER_NUDGE_TYPE_UNKNOWN: SystemCompatibilityInfo.GpuDriverUpdateNudge.GpuDriverNudgeType
        GPU_DRIVER_NUDGE_TYPE_BLOCKS_VULKAN: SystemCompatibilityInfo.GpuDriverUpdateNudge.GpuDriverNudgeType
        GPU_DRIVER_NUDGE_TYPE_NEXUS_ELIGIBLE: SystemCompatibilityInfo.GpuDriverUpdateNudge.GpuDriverNudgeType
        GPU_VENDOR_FIELD_NUMBER: _ClassVar[int]
        GPU_NAME_FIELD_NUMBER: _ClassVar[int]
        GPU_DRIVER_VERSION_FIELD_NUMBER: _ClassVar[int]
        UNIQUE_ID_FIELD_NUMBER: _ClassVar[int]
        GPU_DRIVER_NUDGE_TYPE_FIELD_NUMBER: _ClassVar[int]
        gpu_vendor: str
        gpu_name: str
        gpu_driver_version: str
        unique_id: str
        gpu_driver_nudge_type: SystemCompatibilityInfo.GpuDriverUpdateNudge.GpuDriverNudgeType
        def __init__(self, gpu_vendor: _Optional[str] = ..., gpu_name: _Optional[str] = ..., gpu_driver_version: _Optional[str] = ..., unique_id: _Optional[str] = ..., gpu_driver_nudge_type: _Optional[_Union[SystemCompatibilityInfo.GpuDriverUpdateNudge.GpuDriverNudgeType, str]] = ...) -> None: ...
    EMULATOR_INFO_FIELD_NUMBER: _ClassVar[int]
    HYPERVISOR_INFO_FIELD_NUMBER: _ClassVar[int]
    MACHINE_TIER_FIELD_NUMBER: _ClassVar[int]
    HAS_ENOUGH_CPU_CORES_FIELD_NUMBER: _ClassVar[int]
    HAS_ENOUGH_RAM_FIELD_NUMBER: _ClassVar[int]
    HAS_VIRTUALIZATION_ENABLED_FIELD_NUMBER: _ClassVar[int]
    SUPPORTS_VULKAN_FIELD_NUMBER: _ClassVar[int]
    SUPPORTS_HOUDINI_FIELD_NUMBER: _ClassVar[int]
    GPU_DRIVER_UPDATE_NUDGE_FIELD_NUMBER: _ClassVar[int]
    VIRTUALIZATION_INFO_FIELD_NUMBER: _ClassVar[int]
    CPU_MANUFACTURER_FIELD_NUMBER: _ClassVar[int]
    emulator_info: EmulatorInfo
    hypervisor_info: HypervisorInfo
    machine_tier: SystemCompatibilityInfo.MachineTier
    has_enough_cpu_cores: bool
    has_enough_ram: bool
    has_virtualization_enabled: bool
    supports_vulkan: bool
    supports_houdini: bool
    gpu_driver_update_nudge: SystemCompatibilityInfo.GpuDriverUpdateNudge
    virtualization_info: VirtualizationInfo
    cpu_manufacturer: SystemCompatibilityInfo.CpuManufacturer
    def __init__(self, emulator_info: _Optional[_Union[EmulatorInfo, _Mapping]] = ..., hypervisor_info: _Optional[_Union[HypervisorInfo, _Mapping]] = ..., machine_tier: _Optional[_Union[SystemCompatibilityInfo.MachineTier, str]] = ..., has_enough_cpu_cores: _Optional[bool] = ..., has_enough_ram: _Optional[bool] = ..., has_virtualization_enabled: _Optional[bool] = ..., supports_vulkan: _Optional[bool] = ..., supports_houdini: _Optional[bool] = ..., gpu_driver_update_nudge: _Optional[_Union[SystemCompatibilityInfo.GpuDriverUpdateNudge, _Mapping]] = ..., virtualization_info: _Optional[_Union[VirtualizationInfo, _Mapping]] = ..., cpu_manufacturer: _Optional[_Union[SystemCompatibilityInfo.CpuManufacturer, str]] = ...) -> None: ...

class EmulatorInfo(_message.Message):
    __slots__ = ("system_configured", "initializing", "initialization_progress")
    SYSTEM_CONFIGURED_FIELD_NUMBER: _ClassVar[int]
    INITIALIZING_FIELD_NUMBER: _ClassVar[int]
    INITIALIZATION_PROGRESS_FIELD_NUMBER: _ClassVar[int]
    system_configured: bool
    initializing: bool
    initialization_progress: int
    def __init__(self, system_configured: _Optional[bool] = ..., initializing: _Optional[bool] = ..., initialization_progress: _Optional[int] = ...) -> None: ...

class HypervisorInfo(_message.Message):
    __slots__ = ("state",)
    class HypervisorState(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        UNKNOWN: _ClassVar[HypervisorInfo.HypervisorState]
        ENABLED: _ClassVar[HypervisorInfo.HypervisorState]
        DISABLED: _ClassVar[HypervisorInfo.HypervisorState]
        NEEDS_RESTART: _ClassVar[HypervisorInfo.HypervisorState]
        DISABLED_AND_RISKY: _ClassVar[HypervisorInfo.HypervisorState]
        DISABLED_NEEDS_GHAXM: _ClassVar[HypervisorInfo.HypervisorState]
        ENABLED_GHAXM: _ClassVar[HypervisorInfo.HypervisorState]
        ENABLED_GHAXM_WHPX_RISKY: _ClassVar[HypervisorInfo.HypervisorState]
        ENABLED_GHAXM_WHPX_NEEDS_RESTART: _ClassVar[HypervisorInfo.HypervisorState]
    UNKNOWN: HypervisorInfo.HypervisorState
    ENABLED: HypervisorInfo.HypervisorState
    DISABLED: HypervisorInfo.HypervisorState
    NEEDS_RESTART: HypervisorInfo.HypervisorState
    DISABLED_AND_RISKY: HypervisorInfo.HypervisorState
    DISABLED_NEEDS_GHAXM: HypervisorInfo.HypervisorState
    ENABLED_GHAXM: HypervisorInfo.HypervisorState
    ENABLED_GHAXM_WHPX_RISKY: HypervisorInfo.HypervisorState
    ENABLED_GHAXM_WHPX_NEEDS_RESTART: HypervisorInfo.HypervisorState
    STATE_FIELD_NUMBER: _ClassVar[int]
    state: HypervisorInfo.HypervisorState
    def __init__(self, state: _Optional[_Union[HypervisorInfo.HypervisorState, str]] = ...) -> None: ...

class VirtualizationInfo(_message.Message):
    __slots__ = ("state",)
    class VirtualizationState(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        VIRTUALIZATION_STATE_UNKNOWN: _ClassVar[VirtualizationInfo.VirtualizationState]
        VIRTUALIZATION_STATE_ENABLED: _ClassVar[VirtualizationInfo.VirtualizationState]
        VIRTUALIZATION_STATE_MUST_BE_ENABLED_MANUALLY: _ClassVar[VirtualizationInfo.VirtualizationState]
        VIRTUALIZATION_STATE_CAN_BE_ENABLED_AUTOMATICALLY: _ClassVar[VirtualizationInfo.VirtualizationState]
    VIRTUALIZATION_STATE_UNKNOWN: VirtualizationInfo.VirtualizationState
    VIRTUALIZATION_STATE_ENABLED: VirtualizationInfo.VirtualizationState
    VIRTUALIZATION_STATE_MUST_BE_ENABLED_MANUALLY: VirtualizationInfo.VirtualizationState
    VIRTUALIZATION_STATE_CAN_BE_ENABLED_AUTOMATICALLY: VirtualizationInfo.VirtualizationState
    STATE_FIELD_NUMBER: _ClassVar[int]
    state: VirtualizationInfo.VirtualizationState
    def __init__(self, state: _Optional[_Union[VirtualizationInfo.VirtualizationState, str]] = ...) -> None: ...

class LocalGame(_message.Message):
    __slots__ = ("game_id", "lifecycle", "installed_version_info", "last_launched_timestamp_ms", "installed_timestamp_ms", "platform", "installation_size_bytes", "capabilities", "fallback_game_title", "is_sideloaded")
    class Platform(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        PLATFORM_UNKNOWN: _ClassVar[LocalGame.Platform]
        PLATFORM_ANDROID: _ClassVar[LocalGame.Platform]
        PLATFORM_PC: _ClassVar[LocalGame.Platform]
    PLATFORM_UNKNOWN: LocalGame.Platform
    PLATFORM_ANDROID: LocalGame.Platform
    PLATFORM_PC: LocalGame.Platform
    class Capabilities(_message.Message):
        __slots__ = ("can_pause",)
        CAN_PAUSE_FIELD_NUMBER: _ClassVar[int]
        can_pause: bool
        def __init__(self, can_pause: _Optional[bool] = ...) -> None: ...
    GAME_ID_FIELD_NUMBER: _ClassVar[int]
    LIFECYCLE_FIELD_NUMBER: _ClassVar[int]
    INSTALLED_VERSION_INFO_FIELD_NUMBER: _ClassVar[int]
    LAST_LAUNCHED_TIMESTAMP_MS_FIELD_NUMBER: _ClassVar[int]
    INSTALLED_TIMESTAMP_MS_FIELD_NUMBER: _ClassVar[int]
    PLATFORM_FIELD_NUMBER: _ClassVar[int]
    INSTALLATION_SIZE_BYTES_FIELD_NUMBER: _ClassVar[int]
    CAPABILITIES_FIELD_NUMBER: _ClassVar[int]
    FALLBACK_GAME_TITLE_FIELD_NUMBER: _ClassVar[int]
    IS_SIDELOADED_FIELD_NUMBER: _ClassVar[int]
    game_id: GameId
    lifecycle: Lifecycle
    installed_version_info: VersionInfo
    last_launched_timestamp_ms: int
    installed_timestamp_ms: int
    platform: LocalGame.Platform
    installation_size_bytes: int
    capabilities: LocalGame.Capabilities
    fallback_game_title: str
    is_sideloaded: bool
    def __init__(self, game_id: _Optional[_Union[GameId, _Mapping]] = ..., lifecycle: _Optional[_Union[Lifecycle, _Mapping]] = ..., installed_version_info: _Optional[_Union[VersionInfo, _Mapping]] = ..., last_launched_timestamp_ms: _Optional[int] = ..., installed_timestamp_ms: _Optional[int] = ..., platform: _Optional[_Union[LocalGame.Platform, str]] = ..., installation_size_bytes: _Optional[int] = ..., capabilities: _Optional[_Union[LocalGame.Capabilities, _Mapping]] = ..., fallback_game_title: _Optional[str] = ..., is_sideloaded: _Optional[bool] = ...) -> None: ...

class GameId(_message.Message):
    __slots__ = ("android_package_name",)
    ANDROID_PACKAGE_NAME_FIELD_NUMBER: _ClassVar[int]
    android_package_name: str
    def __init__(self, android_package_name: _Optional[str] = ...) -> None: ...

class Lifecycle(_message.Message):
    __slots__ = ("state", "download_progress_percentage", "download_progress")
    class LifecycleState(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        UNKNOWN_LIFECYCLE_STATE: _ClassVar[Lifecycle.LifecycleState]
        NOT_INSTALLED: _ClassVar[Lifecycle.LifecycleState]
        DOWNLOADING: _ClassVar[Lifecycle.LifecycleState]
        INSTALLING: _ClassVar[Lifecycle.LifecycleState]
        INSTALLED: _ClassVar[Lifecycle.LifecycleState]
        LAUNCHING: _ClassVar[Lifecycle.LifecycleState]
        RUNNING: _ClassVar[Lifecycle.LifecycleState]
        STOPPING: _ClassVar[Lifecycle.LifecycleState]
        PENDING: _ClassVar[Lifecycle.LifecycleState]
        UNINSTALLING: _ClassVar[Lifecycle.LifecycleState]
        INSTALL_FAILURE: _ClassVar[Lifecycle.LifecycleState]
        UPDATE_PENDING: _ClassVar[Lifecycle.LifecycleState]
        UPDATE_DOWNLOADING: _ClassVar[Lifecycle.LifecycleState]
        UPDATE_INSTALLING: _ClassVar[Lifecycle.LifecycleState]
        PAUSED: _ClassVar[Lifecycle.LifecycleState]
        UPDATE_PAUSED: _ClassVar[Lifecycle.LifecycleState]
    UNKNOWN_LIFECYCLE_STATE: Lifecycle.LifecycleState
    NOT_INSTALLED: Lifecycle.LifecycleState
    DOWNLOADING: Lifecycle.LifecycleState
    INSTALLING: Lifecycle.LifecycleState
    INSTALLED: Lifecycle.LifecycleState
    LAUNCHING: Lifecycle.LifecycleState
    RUNNING: Lifecycle.LifecycleState
    STOPPING: Lifecycle.LifecycleState
    PENDING: Lifecycle.LifecycleState
    UNINSTALLING: Lifecycle.LifecycleState
    INSTALL_FAILURE: Lifecycle.LifecycleState
    UPDATE_PENDING: Lifecycle.LifecycleState
    UPDATE_DOWNLOADING: Lifecycle.LifecycleState
    UPDATE_INSTALLING: Lifecycle.LifecycleState
    PAUSED: Lifecycle.LifecycleState
    UPDATE_PAUSED: Lifecycle.LifecycleState
    STATE_FIELD_NUMBER: _ClassVar[int]
    DOWNLOAD_PROGRESS_PERCENTAGE_FIELD_NUMBER: _ClassVar[int]
    DOWNLOAD_PROGRESS_FIELD_NUMBER: _ClassVar[int]
    state: Lifecycle.LifecycleState
    download_progress_percentage: int
    download_progress: DownloadProgress
    def __init__(self, state: _Optional[_Union[Lifecycle.LifecycleState, str]] = ..., download_progress_percentage: _Optional[int] = ..., download_progress: _Optional[_Union[DownloadProgress, _Mapping]] = ...) -> None: ...

class VersionInfo(_message.Message):
    __slots__ = ("version_code",)
    VERSION_CODE_FIELD_NUMBER: _ClassVar[int]
    version_code: int
    def __init__(self, version_code: _Optional[int] = ...) -> None: ...

class AndroidDeviceInfo(_message.Message):
    __slots__ = ("device_id", "battlestar_consistency_token")
    DEVICE_ID_FIELD_NUMBER: _ClassVar[int]
    BATTLESTAR_CONSISTENCY_TOKEN_FIELD_NUMBER: _ClassVar[int]
    device_id: str
    battlestar_consistency_token: str
    def __init__(self, device_id: _Optional[str] = ..., battlestar_consistency_token: _Optional[str] = ...) -> None: ...

class LocalExperimentInfo(_message.Message):
    __slots__ = ("dynasty_enabled", "static_flag", "server_trigger_token", "features")
    DYNASTY_ENABLED_FIELD_NUMBER: _ClassVar[int]
    STATIC_FLAG_FIELD_NUMBER: _ClassVar[int]
    SERVER_TRIGGER_TOKEN_FIELD_NUMBER: _ClassVar[int]
    FEATURES_FIELD_NUMBER: _ClassVar[int]
    dynasty_enabled: bool
    static_flag: _containers.RepeatedScalarFieldContainer[str]
    server_trigger_token: str
    features: _shared_pb2.BattlestarFeatures
    def __init__(self, dynasty_enabled: _Optional[bool] = ..., static_flag: _Optional[_Iterable[str]] = ..., server_trigger_token: _Optional[str] = ..., features: _Optional[_Union[_shared_pb2.BattlestarFeatures, _Mapping]] = ...) -> None: ...

class InstallationInfo(_message.Message):
    __slots__ = ("next_version", "staged_version", "emulator_installation_info", "gds_version")
    NEXT_VERSION_FIELD_NUMBER: _ClassVar[int]
    STAGED_VERSION_FIELD_NUMBER: _ClassVar[int]
    EMULATOR_INSTALLATION_INFO_FIELD_NUMBER: _ClassVar[int]
    GDS_VERSION_FIELD_NUMBER: _ClassVar[int]
    next_version: str
    staged_version: str
    emulator_installation_info: EmulatorInstallationInfo
    gds_version: str
    def __init__(self, next_version: _Optional[str] = ..., staged_version: _Optional[str] = ..., emulator_installation_info: _Optional[_Union[EmulatorInstallationInfo, _Mapping]] = ..., gds_version: _Optional[str] = ...) -> None: ...

class EmulatorInstallationInfo(_message.Message):
    __slots__ = ("pending", "downloading", "installing", "installed", "failed", "blocked")
    class Pending(_message.Message):
        __slots__ = ()
        def __init__(self) -> None: ...
    class Downloading(_message.Message):
        __slots__ = ("downloaded_bytes", "total_bytes")
        DOWNLOADED_BYTES_FIELD_NUMBER: _ClassVar[int]
        TOTAL_BYTES_FIELD_NUMBER: _ClassVar[int]
        downloaded_bytes: int
        total_bytes: int
        def __init__(self, downloaded_bytes: _Optional[int] = ..., total_bytes: _Optional[int] = ...) -> None: ...
    class Installing(_message.Message):
        __slots__ = ("progress_percentage",)
        PROGRESS_PERCENTAGE_FIELD_NUMBER: _ClassVar[int]
        progress_percentage: int
        def __init__(self, progress_percentage: _Optional[int] = ...) -> None: ...
    class Installed(_message.Message):
        __slots__ = ("restart_required",)
        RESTART_REQUIRED_FIELD_NUMBER: _ClassVar[int]
        restart_required: bool
        def __init__(self, restart_required: _Optional[bool] = ...) -> None: ...
    class Failed(_message.Message):
        __slots__ = ("reason", "error_code")
        class Reason(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
            __slots__ = ()
            REASON_UNKNOWN: _ClassVar[EmulatorInstallationInfo.Failed.Reason]
            REASON_INSUFFICIENT_DISK_SPACE: _ClassVar[EmulatorInstallationInfo.Failed.Reason]
        REASON_UNKNOWN: EmulatorInstallationInfo.Failed.Reason
        REASON_INSUFFICIENT_DISK_SPACE: EmulatorInstallationInfo.Failed.Reason
        REASON_FIELD_NUMBER: _ClassVar[int]
        ERROR_CODE_FIELD_NUMBER: _ClassVar[int]
        reason: EmulatorInstallationInfo.Failed.Reason
        error_code: str
        def __init__(self, reason: _Optional[_Union[EmulatorInstallationInfo.Failed.Reason, str]] = ..., error_code: _Optional[str] = ...) -> None: ...
    class Blocked(_message.Message):
        __slots__ = ("reason",)
        class Reason(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
            __slots__ = ()
            REASON_UNKNOWN: _ClassVar[EmulatorInstallationInfo.Blocked.Reason]
            REASON_UPDATE_CONSENT_REQUIRED: _ClassVar[EmulatorInstallationInfo.Blocked.Reason]
        REASON_UNKNOWN: EmulatorInstallationInfo.Blocked.Reason
        REASON_UPDATE_CONSENT_REQUIRED: EmulatorInstallationInfo.Blocked.Reason
        REASON_FIELD_NUMBER: _ClassVar[int]
        reason: EmulatorInstallationInfo.Blocked.Reason
        def __init__(self, reason: _Optional[_Union[EmulatorInstallationInfo.Blocked.Reason, str]] = ...) -> None: ...
    PENDING_FIELD_NUMBER: _ClassVar[int]
    DOWNLOADING_FIELD_NUMBER: _ClassVar[int]
    INSTALLING_FIELD_NUMBER: _ClassVar[int]
    INSTALLED_FIELD_NUMBER: _ClassVar[int]
    FAILED_FIELD_NUMBER: _ClassVar[int]
    BLOCKED_FIELD_NUMBER: _ClassVar[int]
    pending: EmulatorInstallationInfo.Pending
    downloading: EmulatorInstallationInfo.Downloading
    installing: EmulatorInstallationInfo.Installing
    installed: EmulatorInstallationInfo.Installed
    failed: EmulatorInstallationInfo.Failed
    blocked: EmulatorInstallationInfo.Blocked
    def __init__(self, pending: _Optional[_Union[EmulatorInstallationInfo.Pending, _Mapping]] = ..., downloading: _Optional[_Union[EmulatorInstallationInfo.Downloading, _Mapping]] = ..., installing: _Optional[_Union[EmulatorInstallationInfo.Installing, _Mapping]] = ..., installed: _Optional[_Union[EmulatorInstallationInfo.Installed, _Mapping]] = ..., failed: _Optional[_Union[EmulatorInstallationInfo.Failed, _Mapping]] = ..., blocked: _Optional[_Union[EmulatorInstallationInfo.Blocked, _Mapping]] = ...) -> None: ...

class SystemPerformanceInfo(_message.Message):
    __slots__ = ("encoded_performance_characteristics",)
    ENCODED_PERFORMANCE_CHARACTERISTICS_FIELD_NUMBER: _ClassVar[int]
    encoded_performance_characteristics: str
    def __init__(self, encoded_performance_characteristics: _Optional[str] = ...) -> None: ...

class RestartInfo(_message.Message):
    __slots__ = ("continuation_deep_link",)
    CONTINUATION_DEEP_LINK_FIELD_NUMBER: _ClassVar[int]
    continuation_deep_link: str
    def __init__(self, continuation_deep_link: _Optional[str] = ...) -> None: ...

class InstallLocation(_message.Message):
    __slots__ = ("drive", "volume_id", "volume_label")
    DRIVE_FIELD_NUMBER: _ClassVar[int]
    VOLUME_ID_FIELD_NUMBER: _ClassVar[int]
    VOLUME_LABEL_FIELD_NUMBER: _ClassVar[int]
    drive: str
    volume_id: _shared_pb2.VolumeId
    volume_label: str
    def __init__(self, drive: _Optional[str] = ..., volume_id: _Optional[_Union[_shared_pb2.VolumeId, _Mapping]] = ..., volume_label: _Optional[str] = ...) -> None: ...

class DownloadProgress(_message.Message):
    __slots__ = ("speed_metrics", "eta_seconds", "bytes_downloaded", "bytes_total")
    SPEED_METRICS_FIELD_NUMBER: _ClassVar[int]
    ETA_SECONDS_FIELD_NUMBER: _ClassVar[int]
    BYTES_DOWNLOADED_FIELD_NUMBER: _ClassVar[int]
    BYTES_TOTAL_FIELD_NUMBER: _ClassVar[int]
    speed_metrics: DownloadSpeedMetrics
    eta_seconds: int
    bytes_downloaded: int
    bytes_total: int
    def __init__(self, speed_metrics: _Optional[_Union[DownloadSpeedMetrics, _Mapping]] = ..., eta_seconds: _Optional[int] = ..., bytes_downloaded: _Optional[int] = ..., bytes_total: _Optional[int] = ...) -> None: ...

class DownloadSpeedMetrics(_message.Message):
    __slots__ = ("latest_recorded_bytes_per_second",)
    LATEST_RECORDED_BYTES_PER_SECOND_FIELD_NUMBER: _ClassVar[int]
    latest_recorded_bytes_per_second: int
    def __init__(self, latest_recorded_bytes_per_second: _Optional[int] = ...) -> None: ...
