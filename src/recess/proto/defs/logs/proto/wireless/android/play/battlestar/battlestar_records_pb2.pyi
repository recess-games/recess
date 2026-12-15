from recess.proto.defs.dist_proc.aggregation.proto import aggregator_pb2 as _aggregator_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class LoggedInstallVariant(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    LOGGED_INSTALL_VARIANT_UNSPECIFIED: _ClassVar[LoggedInstallVariant]
    LOGGED_INSTALL_VARIANT_FULL: _ClassVar[LoggedInstallVariant]
    LOGGED_INSTALL_VARIANT_NO_EMULATOR: _ClassVar[LoggedInstallVariant]

class ReleaseChannel(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    RELEASE_CHANNEL_UNKNOWN: _ClassVar[ReleaseChannel]
    RELEASE_CHANNEL_PROD: _ClassVar[ReleaseChannel]
    RELEASE_CHANNEL_BETA: _ClassVar[ReleaseChannel]
    RELEASE_CHANNEL_DOGFOOD: _ClassVar[ReleaseChannel]
    RELEASE_CHANNEL_DOGFOOD_CANARY: _ClassVar[ReleaseChannel]
    RELEASE_CHANNEL_FISHFOOD: _ClassVar[ReleaseChannel]
    RELEASE_CHANNEL_NIGHTLY: _ClassVar[ReleaseChannel]
    RELEASE_CHANNEL_CROWDFOOD_WEEKLY: _ClassVar[ReleaseChannel]
    RELEASE_CHANNEL_CROWDFOOD_NIGHTLY: _ClassVar[ReleaseChannel]
    RELEASE_CHANNEL_LOCAL: _ClassVar[ReleaseChannel]
    RELEASE_CHANNEL_DEV: _ClassVar[ReleaseChannel]
    RELEASE_CHANNEL_INTERNAL_DAILY: _ClassVar[ReleaseChannel]
    RELEASE_CHANNEL_INTERNAL_WEEKLY: _ClassVar[ReleaseChannel]
    RELEASE_CHANNEL_INTERNAL_CANDIDATE: _ClassVar[ReleaseChannel]
    RELEASE_CHANNEL_INTERNAL_PROD_MIRROR: _ClassVar[ReleaseChannel]
    RELEASE_CHANNEL_DEV_DOGFOOD: _ClassVar[ReleaseChannel]
    RELEASE_CHANNEL_DEV_DOGFOOD_CANARY: _ClassVar[ReleaseChannel]
    RELEASE_CHANNEL_INTERNAL_EXPERIMENTAL: _ClassVar[ReleaseChannel]
    RELEASE_CHANNEL_DEV_UNKNOWN: _ClassVar[ReleaseChannel]
    RELEASE_CHANNEL_DEV_LOCAL: _ClassVar[ReleaseChannel]
    RELEASE_CHANNEL_DEV_INTERNAL_DAILY: _ClassVar[ReleaseChannel]
    RELEASE_CHANNEL_DEV_INTERNAL_WEEKLY: _ClassVar[ReleaseChannel]
    RELEASE_CHANNEL_DEV_INTERNAL_PROD_MIRROR: _ClassVar[ReleaseChannel]
    RELEASE_CHANNEL_DEV_INTERNAL_CANDIDATE: _ClassVar[ReleaseChannel]
    RELEASE_CHANNEL_TESTING_PROD: _ClassVar[ReleaseChannel]
    RELEASE_CHANNEL_TESTING_INTERNAL: _ClassVar[ReleaseChannel]
    RELEASE_CHANNEL_TESTING_DEV: _ClassVar[ReleaseChannel]
    RELEASE_CHANNEL_TEAMFOOD: _ClassVar[ReleaseChannel]
    RELEASE_CHANNEL_EARLY_ACCESS: _ClassVar[ReleaseChannel]

class GraphicsDriverCurrentness(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    GRAPHICS_DRIVER_CURRENTNESS_UNKNOWN: _ClassVar[GraphicsDriverCurrentness]
    GRAPHICS_DRIVER_CURRENTNESS_ANCIENT: _ClassVar[GraphicsDriverCurrentness]
    GRAPHICS_DRIVER_CURRENTNESS_OUTDATED: _ClassVar[GraphicsDriverCurrentness]
    GRAPHICS_DRIVER_CURRENTNESS_OLDER_THAN_OS: _ClassVar[GraphicsDriverCurrentness]
    GRAPHICS_DRIVER_CURRENTNESS_CURRENT: _ClassVar[GraphicsDriverCurrentness]

class GuestFilesystemType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    FS_TYPE_UNKNOWN: _ClassVar[GuestFilesystemType]
    FS_TYPE_F2FS: _ClassVar[GuestFilesystemType]
    FS_TYPE_EXT4: _ClassVar[GuestFilesystemType]

class DiskInterfaceType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    UNKNOWN: _ClassVar[DiskInterfaceType]
    SCSI: _ClassVar[DiskInterfaceType]
    HDC: _ClassVar[DiskInterfaceType]
    IDE: _ClassVar[DiskInterfaceType]
    USB: _ClassVar[DiskInterfaceType]
    TYPE_1394: _ClassVar[DiskInterfaceType]
    ATAPI: _ClassVar[DiskInterfaceType]
    ATA: _ClassVar[DiskInterfaceType]
    SSA: _ClassVar[DiskInterfaceType]
    FIBRE_CHANNEL: _ClassVar[DiskInterfaceType]
    RAID: _ClassVar[DiskInterfaceType]
    ISCSI: _ClassVar[DiskInterfaceType]
    SAS: _ClassVar[DiskInterfaceType]
    SATA: _ClassVar[DiskInterfaceType]
    SD: _ClassVar[DiskInterfaceType]
    MMC: _ClassVar[DiskInterfaceType]
    FILE_BACKED_VIRTUAL: _ClassVar[DiskInterfaceType]
    STORAGE_SPACES: _ClassVar[DiskInterfaceType]
    NVME: _ClassVar[DiskInterfaceType]

class DiskMediaType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    DISK_MEDIA_UNKNOWN: _ClassVar[DiskMediaType]
    DISK_MEDIA_HDD: _ClassVar[DiskMediaType]
    DISK_MEDIA_SSD: _ClassVar[DiskMediaType]
    DISK_MEDIA_SCM: _ClassVar[DiskMediaType]

class GraphicsApiType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    API_UNKNOWN: _ClassVar[GraphicsApiType]
    API_HOST_ANGLE_D3D: _ClassVar[GraphicsApiType]
    API_GUEST_ANGLE_VK: _ClassVar[GraphicsApiType]
    API_NEXUS: _ClassVar[GraphicsApiType]

class AcquisitionSource(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    ACQUISITION_SOURCE_UNKNOWN: _ClassVar[AcquisitionSource]
    ACQUISITION_SOURCE_WEBSKY_DETAILS_PAGE: _ClassVar[AcquisitionSource]
    ACQUISITION_SOURCE_MICROSITE: _ClassVar[AcquisitionSource]
    ACQUISITION_SOURCE_PREINSTALL: _ClassVar[AcquisitionSource]
    ACQUISITION_SOURCE_WEBSKY_SEARCH_PAGE: _ClassVar[AcquisitionSource]
    ACQUISITION_SOURCE_WEBSKY_HOME_PAGE: _ClassVar[AcquisitionSource]
    ACQUISITION_SOURCE_WEBSKY_OTHER: _ClassVar[AcquisitionSource]
    ACQUISITION_SOURCE_WEBSKY_PC_DETAILS_PAGE: _ClassVar[AcquisitionSource]
    ACQUISITION_SOURCE_WEBSKY_CAMPAIGN_DETAILS_PAGE: _ClassVar[AcquisitionSource]
    ACQUISITION_SOURCE_HARDWARE_COMPONENT_INSTALL: _ClassVar[AcquisitionSource]
    ACQUISITION_SOURCE_UGP_MICROSITE: _ClassVar[AcquisitionSource]
    ACQUISITION_SOURCE_UGP_MICROSITE_V2: _ClassVar[AcquisitionSource]

class AndroidAbi(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    UNKNOWN_ANDROID_ABI: _ClassVar[AndroidAbi]
    ARM64_V8A: _ClassVar[AndroidAbi]
    ARMEABI_V7A: _ClassVar[AndroidAbi]
    X86_64: _ClassVar[AndroidAbi]
    X86: _ClassVar[AndroidAbi]

class GamePlatform(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    GAME_PLATFORM_UNKNOWN: _ClassVar[GamePlatform]
    GAME_PLATFORM_ANDROID: _ClassVar[GamePlatform]
    GAME_PLATFORM_PC_DYNASTY: _ClassVar[GamePlatform]
    GAME_PLATFORM_PC_PMI: _ClassVar[GamePlatform]

class DynastyGameInstallationFlow(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    DYNASTY_GAME_INSTALLATION_FLOW_UNSPECIFIED: _ClassVar[DynastyGameInstallationFlow]
    DYNASTY_GAME_INSTALLATION_FLOW_LEGACY: _ClassVar[DynastyGameInstallationFlow]
    DYNASTY_GAME_INSTALLATION_FLOW_DEVELOPER_INSTALLED: _ClassVar[DynastyGameInstallationFlow]

class MachineTier(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    MACHINE_TIER_UNKNOWN: _ClassVar[MachineTier]
    MACHINE_TIER_UNSUPPORTED: _ClassVar[MachineTier]
    MACHINE_TIER_SILVER: _ClassVar[MachineTier]
    MACHINE_TIER_GOLD: _ClassVar[MachineTier]
    MACHINE_TIER_DIAMOND: _ClassVar[MachineTier]

class HypervisorRiskLevel(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    HYPERVISOR_RISK_LEVEL_UNKNOWN: _ClassVar[HypervisorRiskLevel]
    HYPERVISOR_RISK_LEVEL_KNOWN_GOOD: _ClassVar[HypervisorRiskLevel]
    HYPERVISOR_RISK_LEVEL_KNOWN_BAD: _ClassVar[HypervisorRiskLevel]
    HYPERVISOR_RISK_LEVEL_RISKY: _ClassVar[HypervisorRiskLevel]

class HypervisorRiskReason(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    HYPERVISOR_RISK_REASON_UNKNOWN: _ClassVar[HypervisorRiskReason]
    HYPERVISOR_RISK_REASON_AMD_UMA_FRAME_BUFFER_SIZE_TOO_SMALL: _ClassVar[HypervisorRiskReason]
    HYPERVISOR_RISK_REASON_WINDOWS_ENHANCED_BIOMETRIC_SECURITY: _ClassVar[HypervisorRiskReason]

class CompatibilityMinRequirement(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    COMPATIBILITY_MIN_REQUIREMENT_UNKNOWN: _ClassVar[CompatibilityMinRequirement]
    COMPATIBILITY_MIN_REQUIREMENT_OS_VERSION_TOO_LOW: _ClassVar[CompatibilityMinRequirement]
    COMPATIBILITY_MIN_REQUIREMENT_NOT_ENOUGH_PHYSICAL_CORES: _ClassVar[CompatibilityMinRequirement]
    COMPATIBILITY_MIN_REQUIREMENT_NOT_ENOUGH_LOGICAL_CORES: _ClassVar[CompatibilityMinRequirement]
    COMPATIBILITY_MIN_REQUIREMENT_CPU_GENERATION_NOT_SUPPORTED: _ClassVar[CompatibilityMinRequirement]
    COMPATIBILITY_MIN_REQUIREMENT_AMD_NOT_SUPPORTED_YET: _ClassVar[CompatibilityMinRequirement]
    COMPATIBILITY_MIN_REQUIREMENT_NOT_ENOUGH_RAM: _ClassVar[CompatibilityMinRequirement]
    COMPATIBILITY_MIN_REQUIREMENT_GPU_TIER_BELOW_REQUIRED: _ClassVar[CompatibilityMinRequirement]
    COMPATIBILITY_MIN_REQUIREMENT_SLOWEST_DRIVE_TYPE_IS_HDD: _ClassVar[CompatibilityMinRequirement]
    COMPATIBILITY_MIN_REQUIREMENT_NOT_ENOUGH_DRIVE_SPACE: _ClassVar[CompatibilityMinRequirement]
    COMPATIBILITY_MIN_REQUIREMENT_HARDWARE_VIRTUALIZATION_DISABLED: _ClassVar[CompatibilityMinRequirement]
    COMPATIBILITY_MIN_REQUIREMENT_HYPER_V_DISABLED_AND_KNOWN_BAD: _ClassVar[CompatibilityMinRequirement]
    COMPATIBILITY_MIN_REQUIREMENT_HYPER_V_DISABLED_AND_RISKY: _ClassVar[CompatibilityMinRequirement]
    COMPATIBILITY_MIN_REQUIREMENT_USER_NOT_ADMINISTRATOR: _ClassVar[CompatibilityMinRequirement]
    COMPATIBILITY_MIN_REQUIREMENT_OUT_OF_DATE_DRIVER_VERSION: _ClassVar[CompatibilityMinRequirement]
    COMPATIBILITY_MIN_REQUIREMENT_DISPLAY_NOT_FOUND: _ClassVar[CompatibilityMinRequirement]

class EmulatorExitMethod(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    EMULATOR_EXIT_METHOD_UNKNOWN: _ClassVar[EmulatorExitMethod]
    EMULATOR_EXIT_METHOD_SHUTDOWN_BY_PCS: _ClassVar[EmulatorExitMethod]
    EMULATOR_EXIT_METHOD_SHUTDOWN_BY_ACPI: _ClassVar[EmulatorExitMethod]
    EMULATOR_EXIT_METHOD_SNAPSHOT_TAKEN_AND_KILLED: _ClassVar[EmulatorExitMethod]
    EMULATOR_EXIT_METHOD_KILLED_BY_SIGNAL: _ClassVar[EmulatorExitMethod]
    EMULATOR_EXIT_METHOD_KILLED_BY_JOB_OBJECT: _ClassVar[EmulatorExitMethod]

class EmulatorProcessType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    PROCESS_TYPE_UNKNOWN: _ClassVar[EmulatorProcessType]
    PROCESS_TYPE_MAIN: _ClassVar[EmulatorProcessType]
    PROCESS_TYPE_BLOCK: _ClassVar[EmulatorProcessType]
    PROCESS_TYPE_METRICS: _ClassVar[EmulatorProcessType]
    PROCESS_TYPE_NET: _ClassVar[EmulatorProcessType]
    PROCESS_TYPE_SLIRP: _ClassVar[EmulatorProcessType]
    PROCESS_TYPE_GPU: _ClassVar[EmulatorProcessType]
    PROCESS_TYPE_SOUND: _ClassVar[EmulatorProcessType]
    PROCESS_TYPE_BROKER: _ClassVar[EmulatorProcessType]
    PROCESS_TYPE_SPU: _ClassVar[EmulatorProcessType]

class InternetConnectivityState(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    INTERNET_CONNECTIVITY_UNKNOWN: _ClassVar[InternetConnectivityState]
    INTERNET_CONNECTIVITY_NONE: _ClassVar[InternetConnectivityState]
    INTERNET_CONNECTIVITY_IPV4: _ClassVar[InternetConnectivityState]
    INTERNET_CONNECTIVITY_IPV6: _ClassVar[InternetConnectivityState]
    INTERNET_CONNECTIVITY_DUAL_STACKED: _ClassVar[InternetConnectivityState]

class TextureFormat(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    TEXTURE_FORMAT_UNKNOWN: _ClassVar[TextureFormat]
    TEXTURE_FORMAT_UNCOMPRESSED: _ClassVar[TextureFormat]
    TEXTURE_FORMAT_BC1: _ClassVar[TextureFormat]
    TEXTURE_FORMAT_BC2: _ClassVar[TextureFormat]
    TEXTURE_FORMAT_BC3: _ClassVar[TextureFormat]
    TEXTURE_FORMAT_BC4: _ClassVar[TextureFormat]
    TEXTURE_FORMAT_BC5: _ClassVar[TextureFormat]
    TEXTURE_FORMAT_BC6H: _ClassVar[TextureFormat]
    TEXTURE_FORMAT_BC7: _ClassVar[TextureFormat]
    TEXTURE_FORMAT_ETC2: _ClassVar[TextureFormat]
    TEXTURE_FORMAT_EAC: _ClassVar[TextureFormat]
    TEXTURE_FORMAT_ASTC: _ClassVar[TextureFormat]
    TEXTURE_FORMAT_PVRTC1: _ClassVar[TextureFormat]
    TEXTURE_FORMAT_PVRTC2: _ClassVar[TextureFormat]

class TextureSizeBucket(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    TEXTURE_SIZE_BUCKET_UNKNOWN: _ClassVar[TextureSizeBucket]
    TEXTURE_SIZE_BUCKET_SMALL: _ClassVar[TextureSizeBucket]
    TEXTURE_SIZE_BUCKET_MEDIUM: _ClassVar[TextureSizeBucket]
    TEXTURE_SIZE_BUCKET_LARGE: _ClassVar[TextureSizeBucket]

class TextureBlockSizeBucket(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    TEXTURE_BLOCK_SIZE_BUCKET_UNKNOWN: _ClassVar[TextureBlockSizeBucket]
    TEXTURE_BLOCK_SIZE_BUCKET_SMALL: _ClassVar[TextureBlockSizeBucket]
    TEXTURE_BLOCK_SIZE_BUCKET_MEDIUM: _ClassVar[TextureBlockSizeBucket]
    TEXTURE_BLOCK_SIZE_BUCKET_LARGE: _ClassVar[TextureBlockSizeBucket]

class ToastNotificationCategory(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    TOAST_NOTIFICATION_CATEGORY_UNKNOWN: _ClassVar[ToastNotificationCategory]
    TOAST_NOTIFICATION_CATEGORY_REQUIRED: _ClassVar[ToastNotificationCategory]
    TOAST_NOTIFICATION_CATEGORY_PROMOTIONS: _ClassVar[ToastNotificationCategory]
    TOAST_NOTIFICATION_CATEGORY_UPDATES_AND_NEWS: _ClassVar[ToastNotificationCategory]
    TOAST_NOTIFICATION_CATEGORY_USER_ACTIONS: _ClassVar[ToastNotificationCategory]
    TOAST_NOTIFICATION_CATEGORY_THIRD_PARTY_GAME: _ClassVar[ToastNotificationCategory]

class BattlestarInstallerFolderType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    BATTLESTAR_INSTALLER_FOLDER_TYPE_UNKNOWN: _ClassVar[BattlestarInstallerFolderType]
    BATTLESTAR_INSTALLER_FOLDER_TYPE_DEFAULT: _ClassVar[BattlestarInstallerFolderType]
    BATTLESTAR_INSTALLER_FOLDER_TYPE_CUSTOMIZED: _ClassVar[BattlestarInstallerFolderType]
    BATTLESTAR_INSTALLER_FOLDER_TYPE_INHERITED: _ClassVar[BattlestarInstallerFolderType]
    BATTLESTAR_INSTALLER_FOLDER_TYPE_CUSTOMIZED_V2: _ClassVar[BattlestarInstallerFolderType]

class BattlestarInstallerWindowClosedStage(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    BATTLESTAR_INSTALLER_WINDOW_CLOSED_STAGE_UNKNOWN: _ClassVar[BattlestarInstallerWindowClosedStage]
    BATTLESTAR_INSTALLER_WINDOW_CLOSED_STAGE_BEFORE_INSTALL: _ClassVar[BattlestarInstallerWindowClosedStage]
    BATTLESTAR_INSTALLER_WINDOW_CLOSED_STAGE_DURING_INSTALL: _ClassVar[BattlestarInstallerWindowClosedStage]
    BATTLESTAR_INSTALLER_WINDOW_CLOSED_STAGE_AFTER_INSTALL: _ClassVar[BattlestarInstallerWindowClosedStage]

class WindowMode(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    WINDOW_MODE_UNKNOWN: _ClassVar[WindowMode]
    WINDOW_MODE_FULLSCREEN: _ClassVar[WindowMode]
    WINDOW_MODE_WINDOWED: _ClassVar[WindowMode]

class LaunchGameSource(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    LAUNCH_GAME_SOURCE_UNKNOWN: _ClassVar[LaunchGameSource]
    LAUNCH_GAME_SOURCE_CLIENT: _ClassVar[LaunchGameSource]
    LAUNCH_GAME_SOURCE_CLIENT_SETTINGS_REQUEST: _ClassVar[LaunchGameSource]
    LAUNCH_GAME_SOURCE_CLIENT_ADVANCED_SETTINGS_REQUEST: _ClassVar[LaunchGameSource]
    LAUNCH_GAME_SOURCE_CLIENT_OSS_LICENSE_PAGE_REQUEST: _ClassVar[LaunchGameSource]
    LAUNCH_GAME_SOURCE_TRAY_ICON: _ClassVar[LaunchGameSource]
    LAUNCH_GAME_SOURCE_DOWNLOAD_COMPLETE_NOTIFICATION: _ClassVar[LaunchGameSource]
    LAUNCH_GAME_SOURCE_ANDROID_NOTIFICATION: _ClassVar[LaunchGameSource]
    LAUNCH_GAME_SOURCE_CHANGE_RESOLUTION: _ClassVar[LaunchGameSource]
    LAUNCH_GAME_SOURCE_REVERT_RESOLUTION: _ClassVar[LaunchGameSource]
    LAUNCH_GAME_SOURCE_BSS_TAC: _ClassVar[LaunchGameSource]
    LAUNCH_GAME_SOURCE_SHORTCUT_GENERIC: _ClassVar[LaunchGameSource]
    LAUNCH_GAME_SOURCE_SHORTCUT_START_MENU: _ClassVar[LaunchGameSource]
    LAUNCH_GAME_SOURCE_SHORTCUT_DESKTOP: _ClassVar[LaunchGameSource]
    LAUNCH_GAME_SOURCE_SHORTCUT_GDS: _ClassVar[LaunchGameSource]

class OnboardingMethod(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    ONBOARDING_METHOD_UNKNOWN: _ClassVar[OnboardingMethod]
    ONBOARDING_METHOD_LEGACY: _ClassVar[OnboardingMethod]
    ONBOARDING_METHOD_FTUEV3: _ClassVar[OnboardingMethod]
    ONBOARDING_METHOD_FTUEV3_REVISION_1: _ClassVar[OnboardingMethod]

class HypervisorType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    HYPERVISOR_TYPE_UNKNOWN: _ClassVar[HypervisorType]
    HYPERVISOR_TYPE_NONE: _ClassVar[HypervisorType]
    HYPERVISOR_TYPE_WHPX: _ClassVar[HypervisorType]
    HYPERVISOR_TYPE_GHAXM: _ClassVar[HypervisorType]

class BiosV12nStatus(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    BIOS_V12N_STATUS_UNKNOWN: _ClassVar[BiosV12nStatus]
    BIOS_V12N_STATUS_SUCCESS: _ClassVar[BiosV12nStatus]
    BIOS_V12N_STATUS_SET_FAILED: _ClassVar[BiosV12nStatus]
    BIOS_V12N_STATUS_FAILED_AFTER_REBOOT: _ClassVar[BiosV12nStatus]
    BIOS_V12N_STATUS_SET_SUCCEEDED: _ClassVar[BiosV12nStatus]
    BIOS_V12N_STATUS_SET_FAILED_WMI_FETCH_FAILED: _ClassVar[BiosV12nStatus]
    BIOS_V12N_STATUS_SET_FAILED_UNSUPPORTED_OEM: _ClassVar[BiosV12nStatus]
    BIOS_V12N_STATUS_SET_FAILED_GET_DB_FAILED: _ClassVar[BiosV12nStatus]
    BIOS_V12N_STATUS_SET_FAILED_UNSUPPORTED_DEVICE: _ClassVar[BiosV12nStatus]
    BIOS_V12N_STATUS_SET_FAILED_WMI_THREAD_FAILED: _ClassVar[BiosV12nStatus]
    BIOS_V12N_STATUS_SET_FAILED_ACQUIRE_PRIVILEGE_FAILED: _ClassVar[BiosV12nStatus]
    BIOS_V12N_STATUS_SET_FAILED_GET_FIRMWARE_TYPE_FAILED: _ClassVar[BiosV12nStatus]
    BIOS_V12N_STATUS_SET_FAILED_NOT_UEFI_FIRMWARE: _ClassVar[BiosV12nStatus]
    BIOS_V12N_STATUS_SET_FAILED_NV_DATA_READ_FAILED: _ClassVar[BiosV12nStatus]
    BIOS_V12N_STATUS_SET_FAILED_NV_DATA_LOCKED: _ClassVar[BiosV12nStatus]
    BIOS_V12N_STATUS_SET_FAILED_V12N_READ_FAILED: _ClassVar[BiosV12nStatus]
    BIOS_V12N_STATUS_SET_FAILED_V12N_WRITE_FAILED: _ClassVar[BiosV12nStatus]
    BIOS_V12N_STATUS_INSTALL_HYPERVISOR_FAILED: _ClassVar[BiosV12nStatus]

class GhaxmIncompatibilityReason(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    GHAXM_INCOMPATIBILITY_REASON_UNKNOWN: _ClassVar[GhaxmIncompatibilityReason]
    GHAXM_INCOMPATIBILITY_REASON_NONE: _ClassVar[GhaxmIncompatibilityReason]
    GHAXM_INCOMPATIBILITY_REASON_FAILED_CONFIGURE_VCPU: _ClassVar[GhaxmIncompatibilityReason]
    GHAXM_INCOMPATIBILITY_REASON_NOT_OFFERED: _ClassVar[GhaxmIncompatibilityReason]
    GHAXM_INCOMPATIBILITY_REASON_NO_VIRTUALIZATION: _ClassVar[GhaxmIncompatibilityReason]
    GHAXM_INCOMPATIBILITY_REASON_DRIVER_MISSING: _ClassVar[GhaxmIncompatibilityReason]
    GHAXM_INCOMPATIBILITY_REASON_CPU_AMD: _ClassVar[GhaxmIncompatibilityReason]
    GHAXM_INCOMPATIBILITY_REASON_DOUBLE_FAULT: _ClassVar[GhaxmIncompatibilityReason]
    GHAXM_INCOMPATIBILITY_REASON_INCOMPATIBLE_SOFTWARE: _ClassVar[GhaxmIncompatibilityReason]
    GHAXM_INCOMPATIBILITY_REASON_LOW_MEMORY: _ClassVar[GhaxmIncompatibilityReason]
    GHAXM_INCOMPATIBILITY_REASON_INCOMPATIBLE_PROCESSOR_FAMILY: _ClassVar[GhaxmIncompatibilityReason]

class ShortcutLocation(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    SHORTCUT_LOCATION_UNKNOWN: _ClassVar[ShortcutLocation]
    SHORTCUT_LOCATION_START_MENU: _ClassVar[ShortcutLocation]
    SHORTCUT_LOCATION_DESKTOP: _ClassVar[ShortcutLocation]

class ProblematicPackageDialogOutcome(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    PACKAGE_DIALOG_OUTCOME_UNKNOWN: _ClassVar[ProblematicPackageDialogOutcome]
    PACKAGE_DIALOG_OUTCOME_UNINSTALL: _ClassVar[ProblematicPackageDialogOutcome]
    PACKAGE_DIALOG_OUTCOME_IGNORE: _ClassVar[ProblematicPackageDialogOutcome]
    PACKAGE_DIALOG_OUTCOME_CANCEL: _ClassVar[ProblematicPackageDialogOutcome]

class SystemComponentType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    COMPONENT_TYPE_UNKNOWN: _ClassVar[SystemComponentType]
    COMPONENT_TYPE_EMULATOR: _ClassVar[SystemComponentType]

class PpmCommandType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    PPM_COMMAND_TYPE_UNKNOWN: _ClassVar[PpmCommandType]
    PPM_COMMAND_TYPE_DOWNLOAD: _ClassVar[PpmCommandType]
    PPM_COMMAND_TYPE_INSTALL: _ClassVar[PpmCommandType]
    PPM_COMMAND_TYPE_FINALIZE: _ClassVar[PpmCommandType]
    PPM_COMMAND_TYPE_UNINSTALL: _ClassVar[PpmCommandType]
    PPM_COMMAND_TYPE_CLEANUP: _ClassVar[PpmCommandType]

class PpmDownloadMode(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    PPM_DOWNLOAD_MODE_UNKNOWN: _ClassVar[PpmDownloadMode]
    PPM_DOWNLOAD_MODE_NEW: _ClassVar[PpmDownloadMode]
    PPM_DOWNLOAD_MODE_DOWNLOAD_RESUMED: _ClassVar[PpmDownloadMode]
    PPM_DOWNLOAD_MODE_DECOMPRESSION_RESUMED: _ClassVar[PpmDownloadMode]

class ReasonForFullDownloadAttempt(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    REASON_FOR_FULL_DOWNLOAD_ATTEMPT_UNKNOWN: _ClassVar[ReasonForFullDownloadAttempt]
    REASON_FOR_FULL_DOWNLOAD_ATTEMPT_PATCH_NOT_AVAILABLE: _ClassVar[ReasonForFullDownloadAttempt]
    REASON_FOR_FULL_DOWNLOAD_ATTEMPT_PATCH_RETRIABLE_FAILURE_LIMIT_REACHED: _ClassVar[ReasonForFullDownloadAttempt]
    REASON_FOR_FULL_DOWNLOAD_ATTEMPT_PATCH_NON_RETRIABLE_FAILURE: _ClassVar[ReasonForFullDownloadAttempt]
    REASON_FOR_FULL_DOWNLOAD_ATTEMPT_PATCH_INSTALL_FAILURE: _ClassVar[ReasonForFullDownloadAttempt]
    REASON_FOR_FULL_DOWNLOAD_ATTEMPT_FULL_DOWNLOAD_RESUMED: _ClassVar[ReasonForFullDownloadAttempt]

class StartupPathFlagState(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    STARTUP_PATH_FLAG_STATE_UNKNOWN: _ClassVar[StartupPathFlagState]
    STARTUP_PATH_FLAG_STATE_TENTATIVE: _ClassVar[StartupPathFlagState]
    STARTUP_PATH_FLAG_STATE_ATTEMPTED: _ClassVar[StartupPathFlagState]
    STARTUP_PATH_FLAG_STATE_COMMITTED: _ClassVar[StartupPathFlagState]
    STARTUP_PATH_FLAG_STATE_FAILED: _ClassVar[StartupPathFlagState]
    STARTUP_PATH_FLAG_STATE_DEFERRED: _ClassVar[StartupPathFlagState]
    STARTUP_PATH_FLAG_STATE_SUSPENDED: _ClassVar[StartupPathFlagState]
LOGGED_INSTALL_VARIANT_UNSPECIFIED: LoggedInstallVariant
LOGGED_INSTALL_VARIANT_FULL: LoggedInstallVariant
LOGGED_INSTALL_VARIANT_NO_EMULATOR: LoggedInstallVariant
RELEASE_CHANNEL_UNKNOWN: ReleaseChannel
RELEASE_CHANNEL_PROD: ReleaseChannel
RELEASE_CHANNEL_BETA: ReleaseChannel
RELEASE_CHANNEL_DOGFOOD: ReleaseChannel
RELEASE_CHANNEL_DOGFOOD_CANARY: ReleaseChannel
RELEASE_CHANNEL_FISHFOOD: ReleaseChannel
RELEASE_CHANNEL_NIGHTLY: ReleaseChannel
RELEASE_CHANNEL_CROWDFOOD_WEEKLY: ReleaseChannel
RELEASE_CHANNEL_CROWDFOOD_NIGHTLY: ReleaseChannel
RELEASE_CHANNEL_LOCAL: ReleaseChannel
RELEASE_CHANNEL_DEV: ReleaseChannel
RELEASE_CHANNEL_INTERNAL_DAILY: ReleaseChannel
RELEASE_CHANNEL_INTERNAL_WEEKLY: ReleaseChannel
RELEASE_CHANNEL_INTERNAL_CANDIDATE: ReleaseChannel
RELEASE_CHANNEL_INTERNAL_PROD_MIRROR: ReleaseChannel
RELEASE_CHANNEL_DEV_DOGFOOD: ReleaseChannel
RELEASE_CHANNEL_DEV_DOGFOOD_CANARY: ReleaseChannel
RELEASE_CHANNEL_INTERNAL_EXPERIMENTAL: ReleaseChannel
RELEASE_CHANNEL_DEV_UNKNOWN: ReleaseChannel
RELEASE_CHANNEL_DEV_LOCAL: ReleaseChannel
RELEASE_CHANNEL_DEV_INTERNAL_DAILY: ReleaseChannel
RELEASE_CHANNEL_DEV_INTERNAL_WEEKLY: ReleaseChannel
RELEASE_CHANNEL_DEV_INTERNAL_PROD_MIRROR: ReleaseChannel
RELEASE_CHANNEL_DEV_INTERNAL_CANDIDATE: ReleaseChannel
RELEASE_CHANNEL_TESTING_PROD: ReleaseChannel
RELEASE_CHANNEL_TESTING_INTERNAL: ReleaseChannel
RELEASE_CHANNEL_TESTING_DEV: ReleaseChannel
RELEASE_CHANNEL_TEAMFOOD: ReleaseChannel
RELEASE_CHANNEL_EARLY_ACCESS: ReleaseChannel
GRAPHICS_DRIVER_CURRENTNESS_UNKNOWN: GraphicsDriverCurrentness
GRAPHICS_DRIVER_CURRENTNESS_ANCIENT: GraphicsDriverCurrentness
GRAPHICS_DRIVER_CURRENTNESS_OUTDATED: GraphicsDriverCurrentness
GRAPHICS_DRIVER_CURRENTNESS_OLDER_THAN_OS: GraphicsDriverCurrentness
GRAPHICS_DRIVER_CURRENTNESS_CURRENT: GraphicsDriverCurrentness
FS_TYPE_UNKNOWN: GuestFilesystemType
FS_TYPE_F2FS: GuestFilesystemType
FS_TYPE_EXT4: GuestFilesystemType
UNKNOWN: DiskInterfaceType
SCSI: DiskInterfaceType
HDC: DiskInterfaceType
IDE: DiskInterfaceType
USB: DiskInterfaceType
TYPE_1394: DiskInterfaceType
ATAPI: DiskInterfaceType
ATA: DiskInterfaceType
SSA: DiskInterfaceType
FIBRE_CHANNEL: DiskInterfaceType
RAID: DiskInterfaceType
ISCSI: DiskInterfaceType
SAS: DiskInterfaceType
SATA: DiskInterfaceType
SD: DiskInterfaceType
MMC: DiskInterfaceType
FILE_BACKED_VIRTUAL: DiskInterfaceType
STORAGE_SPACES: DiskInterfaceType
NVME: DiskInterfaceType
DISK_MEDIA_UNKNOWN: DiskMediaType
DISK_MEDIA_HDD: DiskMediaType
DISK_MEDIA_SSD: DiskMediaType
DISK_MEDIA_SCM: DiskMediaType
API_UNKNOWN: GraphicsApiType
API_HOST_ANGLE_D3D: GraphicsApiType
API_GUEST_ANGLE_VK: GraphicsApiType
API_NEXUS: GraphicsApiType
ACQUISITION_SOURCE_UNKNOWN: AcquisitionSource
ACQUISITION_SOURCE_WEBSKY_DETAILS_PAGE: AcquisitionSource
ACQUISITION_SOURCE_MICROSITE: AcquisitionSource
ACQUISITION_SOURCE_PREINSTALL: AcquisitionSource
ACQUISITION_SOURCE_WEBSKY_SEARCH_PAGE: AcquisitionSource
ACQUISITION_SOURCE_WEBSKY_HOME_PAGE: AcquisitionSource
ACQUISITION_SOURCE_WEBSKY_OTHER: AcquisitionSource
ACQUISITION_SOURCE_WEBSKY_PC_DETAILS_PAGE: AcquisitionSource
ACQUISITION_SOURCE_WEBSKY_CAMPAIGN_DETAILS_PAGE: AcquisitionSource
ACQUISITION_SOURCE_HARDWARE_COMPONENT_INSTALL: AcquisitionSource
ACQUISITION_SOURCE_UGP_MICROSITE: AcquisitionSource
ACQUISITION_SOURCE_UGP_MICROSITE_V2: AcquisitionSource
UNKNOWN_ANDROID_ABI: AndroidAbi
ARM64_V8A: AndroidAbi
ARMEABI_V7A: AndroidAbi
X86_64: AndroidAbi
X86: AndroidAbi
GAME_PLATFORM_UNKNOWN: GamePlatform
GAME_PLATFORM_ANDROID: GamePlatform
GAME_PLATFORM_PC_DYNASTY: GamePlatform
GAME_PLATFORM_PC_PMI: GamePlatform
DYNASTY_GAME_INSTALLATION_FLOW_UNSPECIFIED: DynastyGameInstallationFlow
DYNASTY_GAME_INSTALLATION_FLOW_LEGACY: DynastyGameInstallationFlow
DYNASTY_GAME_INSTALLATION_FLOW_DEVELOPER_INSTALLED: DynastyGameInstallationFlow
MACHINE_TIER_UNKNOWN: MachineTier
MACHINE_TIER_UNSUPPORTED: MachineTier
MACHINE_TIER_SILVER: MachineTier
MACHINE_TIER_GOLD: MachineTier
MACHINE_TIER_DIAMOND: MachineTier
HYPERVISOR_RISK_LEVEL_UNKNOWN: HypervisorRiskLevel
HYPERVISOR_RISK_LEVEL_KNOWN_GOOD: HypervisorRiskLevel
HYPERVISOR_RISK_LEVEL_KNOWN_BAD: HypervisorRiskLevel
HYPERVISOR_RISK_LEVEL_RISKY: HypervisorRiskLevel
HYPERVISOR_RISK_REASON_UNKNOWN: HypervisorRiskReason
HYPERVISOR_RISK_REASON_AMD_UMA_FRAME_BUFFER_SIZE_TOO_SMALL: HypervisorRiskReason
HYPERVISOR_RISK_REASON_WINDOWS_ENHANCED_BIOMETRIC_SECURITY: HypervisorRiskReason
COMPATIBILITY_MIN_REQUIREMENT_UNKNOWN: CompatibilityMinRequirement
COMPATIBILITY_MIN_REQUIREMENT_OS_VERSION_TOO_LOW: CompatibilityMinRequirement
COMPATIBILITY_MIN_REQUIREMENT_NOT_ENOUGH_PHYSICAL_CORES: CompatibilityMinRequirement
COMPATIBILITY_MIN_REQUIREMENT_NOT_ENOUGH_LOGICAL_CORES: CompatibilityMinRequirement
COMPATIBILITY_MIN_REQUIREMENT_CPU_GENERATION_NOT_SUPPORTED: CompatibilityMinRequirement
COMPATIBILITY_MIN_REQUIREMENT_AMD_NOT_SUPPORTED_YET: CompatibilityMinRequirement
COMPATIBILITY_MIN_REQUIREMENT_NOT_ENOUGH_RAM: CompatibilityMinRequirement
COMPATIBILITY_MIN_REQUIREMENT_GPU_TIER_BELOW_REQUIRED: CompatibilityMinRequirement
COMPATIBILITY_MIN_REQUIREMENT_SLOWEST_DRIVE_TYPE_IS_HDD: CompatibilityMinRequirement
COMPATIBILITY_MIN_REQUIREMENT_NOT_ENOUGH_DRIVE_SPACE: CompatibilityMinRequirement
COMPATIBILITY_MIN_REQUIREMENT_HARDWARE_VIRTUALIZATION_DISABLED: CompatibilityMinRequirement
COMPATIBILITY_MIN_REQUIREMENT_HYPER_V_DISABLED_AND_KNOWN_BAD: CompatibilityMinRequirement
COMPATIBILITY_MIN_REQUIREMENT_HYPER_V_DISABLED_AND_RISKY: CompatibilityMinRequirement
COMPATIBILITY_MIN_REQUIREMENT_USER_NOT_ADMINISTRATOR: CompatibilityMinRequirement
COMPATIBILITY_MIN_REQUIREMENT_OUT_OF_DATE_DRIVER_VERSION: CompatibilityMinRequirement
COMPATIBILITY_MIN_REQUIREMENT_DISPLAY_NOT_FOUND: CompatibilityMinRequirement
EMULATOR_EXIT_METHOD_UNKNOWN: EmulatorExitMethod
EMULATOR_EXIT_METHOD_SHUTDOWN_BY_PCS: EmulatorExitMethod
EMULATOR_EXIT_METHOD_SHUTDOWN_BY_ACPI: EmulatorExitMethod
EMULATOR_EXIT_METHOD_SNAPSHOT_TAKEN_AND_KILLED: EmulatorExitMethod
EMULATOR_EXIT_METHOD_KILLED_BY_SIGNAL: EmulatorExitMethod
EMULATOR_EXIT_METHOD_KILLED_BY_JOB_OBJECT: EmulatorExitMethod
PROCESS_TYPE_UNKNOWN: EmulatorProcessType
PROCESS_TYPE_MAIN: EmulatorProcessType
PROCESS_TYPE_BLOCK: EmulatorProcessType
PROCESS_TYPE_METRICS: EmulatorProcessType
PROCESS_TYPE_NET: EmulatorProcessType
PROCESS_TYPE_SLIRP: EmulatorProcessType
PROCESS_TYPE_GPU: EmulatorProcessType
PROCESS_TYPE_SOUND: EmulatorProcessType
PROCESS_TYPE_BROKER: EmulatorProcessType
PROCESS_TYPE_SPU: EmulatorProcessType
INTERNET_CONNECTIVITY_UNKNOWN: InternetConnectivityState
INTERNET_CONNECTIVITY_NONE: InternetConnectivityState
INTERNET_CONNECTIVITY_IPV4: InternetConnectivityState
INTERNET_CONNECTIVITY_IPV6: InternetConnectivityState
INTERNET_CONNECTIVITY_DUAL_STACKED: InternetConnectivityState
TEXTURE_FORMAT_UNKNOWN: TextureFormat
TEXTURE_FORMAT_UNCOMPRESSED: TextureFormat
TEXTURE_FORMAT_BC1: TextureFormat
TEXTURE_FORMAT_BC2: TextureFormat
TEXTURE_FORMAT_BC3: TextureFormat
TEXTURE_FORMAT_BC4: TextureFormat
TEXTURE_FORMAT_BC5: TextureFormat
TEXTURE_FORMAT_BC6H: TextureFormat
TEXTURE_FORMAT_BC7: TextureFormat
TEXTURE_FORMAT_ETC2: TextureFormat
TEXTURE_FORMAT_EAC: TextureFormat
TEXTURE_FORMAT_ASTC: TextureFormat
TEXTURE_FORMAT_PVRTC1: TextureFormat
TEXTURE_FORMAT_PVRTC2: TextureFormat
TEXTURE_SIZE_BUCKET_UNKNOWN: TextureSizeBucket
TEXTURE_SIZE_BUCKET_SMALL: TextureSizeBucket
TEXTURE_SIZE_BUCKET_MEDIUM: TextureSizeBucket
TEXTURE_SIZE_BUCKET_LARGE: TextureSizeBucket
TEXTURE_BLOCK_SIZE_BUCKET_UNKNOWN: TextureBlockSizeBucket
TEXTURE_BLOCK_SIZE_BUCKET_SMALL: TextureBlockSizeBucket
TEXTURE_BLOCK_SIZE_BUCKET_MEDIUM: TextureBlockSizeBucket
TEXTURE_BLOCK_SIZE_BUCKET_LARGE: TextureBlockSizeBucket
TOAST_NOTIFICATION_CATEGORY_UNKNOWN: ToastNotificationCategory
TOAST_NOTIFICATION_CATEGORY_REQUIRED: ToastNotificationCategory
TOAST_NOTIFICATION_CATEGORY_PROMOTIONS: ToastNotificationCategory
TOAST_NOTIFICATION_CATEGORY_UPDATES_AND_NEWS: ToastNotificationCategory
TOAST_NOTIFICATION_CATEGORY_USER_ACTIONS: ToastNotificationCategory
TOAST_NOTIFICATION_CATEGORY_THIRD_PARTY_GAME: ToastNotificationCategory
BATTLESTAR_INSTALLER_FOLDER_TYPE_UNKNOWN: BattlestarInstallerFolderType
BATTLESTAR_INSTALLER_FOLDER_TYPE_DEFAULT: BattlestarInstallerFolderType
BATTLESTAR_INSTALLER_FOLDER_TYPE_CUSTOMIZED: BattlestarInstallerFolderType
BATTLESTAR_INSTALLER_FOLDER_TYPE_INHERITED: BattlestarInstallerFolderType
BATTLESTAR_INSTALLER_FOLDER_TYPE_CUSTOMIZED_V2: BattlestarInstallerFolderType
BATTLESTAR_INSTALLER_WINDOW_CLOSED_STAGE_UNKNOWN: BattlestarInstallerWindowClosedStage
BATTLESTAR_INSTALLER_WINDOW_CLOSED_STAGE_BEFORE_INSTALL: BattlestarInstallerWindowClosedStage
BATTLESTAR_INSTALLER_WINDOW_CLOSED_STAGE_DURING_INSTALL: BattlestarInstallerWindowClosedStage
BATTLESTAR_INSTALLER_WINDOW_CLOSED_STAGE_AFTER_INSTALL: BattlestarInstallerWindowClosedStage
WINDOW_MODE_UNKNOWN: WindowMode
WINDOW_MODE_FULLSCREEN: WindowMode
WINDOW_MODE_WINDOWED: WindowMode
LAUNCH_GAME_SOURCE_UNKNOWN: LaunchGameSource
LAUNCH_GAME_SOURCE_CLIENT: LaunchGameSource
LAUNCH_GAME_SOURCE_CLIENT_SETTINGS_REQUEST: LaunchGameSource
LAUNCH_GAME_SOURCE_CLIENT_ADVANCED_SETTINGS_REQUEST: LaunchGameSource
LAUNCH_GAME_SOURCE_CLIENT_OSS_LICENSE_PAGE_REQUEST: LaunchGameSource
LAUNCH_GAME_SOURCE_TRAY_ICON: LaunchGameSource
LAUNCH_GAME_SOURCE_DOWNLOAD_COMPLETE_NOTIFICATION: LaunchGameSource
LAUNCH_GAME_SOURCE_ANDROID_NOTIFICATION: LaunchGameSource
LAUNCH_GAME_SOURCE_CHANGE_RESOLUTION: LaunchGameSource
LAUNCH_GAME_SOURCE_REVERT_RESOLUTION: LaunchGameSource
LAUNCH_GAME_SOURCE_BSS_TAC: LaunchGameSource
LAUNCH_GAME_SOURCE_SHORTCUT_GENERIC: LaunchGameSource
LAUNCH_GAME_SOURCE_SHORTCUT_START_MENU: LaunchGameSource
LAUNCH_GAME_SOURCE_SHORTCUT_DESKTOP: LaunchGameSource
LAUNCH_GAME_SOURCE_SHORTCUT_GDS: LaunchGameSource
ONBOARDING_METHOD_UNKNOWN: OnboardingMethod
ONBOARDING_METHOD_LEGACY: OnboardingMethod
ONBOARDING_METHOD_FTUEV3: OnboardingMethod
ONBOARDING_METHOD_FTUEV3_REVISION_1: OnboardingMethod
HYPERVISOR_TYPE_UNKNOWN: HypervisorType
HYPERVISOR_TYPE_NONE: HypervisorType
HYPERVISOR_TYPE_WHPX: HypervisorType
HYPERVISOR_TYPE_GHAXM: HypervisorType
BIOS_V12N_STATUS_UNKNOWN: BiosV12nStatus
BIOS_V12N_STATUS_SUCCESS: BiosV12nStatus
BIOS_V12N_STATUS_SET_FAILED: BiosV12nStatus
BIOS_V12N_STATUS_FAILED_AFTER_REBOOT: BiosV12nStatus
BIOS_V12N_STATUS_SET_SUCCEEDED: BiosV12nStatus
BIOS_V12N_STATUS_SET_FAILED_WMI_FETCH_FAILED: BiosV12nStatus
BIOS_V12N_STATUS_SET_FAILED_UNSUPPORTED_OEM: BiosV12nStatus
BIOS_V12N_STATUS_SET_FAILED_GET_DB_FAILED: BiosV12nStatus
BIOS_V12N_STATUS_SET_FAILED_UNSUPPORTED_DEVICE: BiosV12nStatus
BIOS_V12N_STATUS_SET_FAILED_WMI_THREAD_FAILED: BiosV12nStatus
BIOS_V12N_STATUS_SET_FAILED_ACQUIRE_PRIVILEGE_FAILED: BiosV12nStatus
BIOS_V12N_STATUS_SET_FAILED_GET_FIRMWARE_TYPE_FAILED: BiosV12nStatus
BIOS_V12N_STATUS_SET_FAILED_NOT_UEFI_FIRMWARE: BiosV12nStatus
BIOS_V12N_STATUS_SET_FAILED_NV_DATA_READ_FAILED: BiosV12nStatus
BIOS_V12N_STATUS_SET_FAILED_NV_DATA_LOCKED: BiosV12nStatus
BIOS_V12N_STATUS_SET_FAILED_V12N_READ_FAILED: BiosV12nStatus
BIOS_V12N_STATUS_SET_FAILED_V12N_WRITE_FAILED: BiosV12nStatus
BIOS_V12N_STATUS_INSTALL_HYPERVISOR_FAILED: BiosV12nStatus
GHAXM_INCOMPATIBILITY_REASON_UNKNOWN: GhaxmIncompatibilityReason
GHAXM_INCOMPATIBILITY_REASON_NONE: GhaxmIncompatibilityReason
GHAXM_INCOMPATIBILITY_REASON_FAILED_CONFIGURE_VCPU: GhaxmIncompatibilityReason
GHAXM_INCOMPATIBILITY_REASON_NOT_OFFERED: GhaxmIncompatibilityReason
GHAXM_INCOMPATIBILITY_REASON_NO_VIRTUALIZATION: GhaxmIncompatibilityReason
GHAXM_INCOMPATIBILITY_REASON_DRIVER_MISSING: GhaxmIncompatibilityReason
GHAXM_INCOMPATIBILITY_REASON_CPU_AMD: GhaxmIncompatibilityReason
GHAXM_INCOMPATIBILITY_REASON_DOUBLE_FAULT: GhaxmIncompatibilityReason
GHAXM_INCOMPATIBILITY_REASON_INCOMPATIBLE_SOFTWARE: GhaxmIncompatibilityReason
GHAXM_INCOMPATIBILITY_REASON_LOW_MEMORY: GhaxmIncompatibilityReason
GHAXM_INCOMPATIBILITY_REASON_INCOMPATIBLE_PROCESSOR_FAMILY: GhaxmIncompatibilityReason
SHORTCUT_LOCATION_UNKNOWN: ShortcutLocation
SHORTCUT_LOCATION_START_MENU: ShortcutLocation
SHORTCUT_LOCATION_DESKTOP: ShortcutLocation
PACKAGE_DIALOG_OUTCOME_UNKNOWN: ProblematicPackageDialogOutcome
PACKAGE_DIALOG_OUTCOME_UNINSTALL: ProblematicPackageDialogOutcome
PACKAGE_DIALOG_OUTCOME_IGNORE: ProblematicPackageDialogOutcome
PACKAGE_DIALOG_OUTCOME_CANCEL: ProblematicPackageDialogOutcome
COMPONENT_TYPE_UNKNOWN: SystemComponentType
COMPONENT_TYPE_EMULATOR: SystemComponentType
PPM_COMMAND_TYPE_UNKNOWN: PpmCommandType
PPM_COMMAND_TYPE_DOWNLOAD: PpmCommandType
PPM_COMMAND_TYPE_INSTALL: PpmCommandType
PPM_COMMAND_TYPE_FINALIZE: PpmCommandType
PPM_COMMAND_TYPE_UNINSTALL: PpmCommandType
PPM_COMMAND_TYPE_CLEANUP: PpmCommandType
PPM_DOWNLOAD_MODE_UNKNOWN: PpmDownloadMode
PPM_DOWNLOAD_MODE_NEW: PpmDownloadMode
PPM_DOWNLOAD_MODE_DOWNLOAD_RESUMED: PpmDownloadMode
PPM_DOWNLOAD_MODE_DECOMPRESSION_RESUMED: PpmDownloadMode
REASON_FOR_FULL_DOWNLOAD_ATTEMPT_UNKNOWN: ReasonForFullDownloadAttempt
REASON_FOR_FULL_DOWNLOAD_ATTEMPT_PATCH_NOT_AVAILABLE: ReasonForFullDownloadAttempt
REASON_FOR_FULL_DOWNLOAD_ATTEMPT_PATCH_RETRIABLE_FAILURE_LIMIT_REACHED: ReasonForFullDownloadAttempt
REASON_FOR_FULL_DOWNLOAD_ATTEMPT_PATCH_NON_RETRIABLE_FAILURE: ReasonForFullDownloadAttempt
REASON_FOR_FULL_DOWNLOAD_ATTEMPT_PATCH_INSTALL_FAILURE: ReasonForFullDownloadAttempt
REASON_FOR_FULL_DOWNLOAD_ATTEMPT_FULL_DOWNLOAD_RESUMED: ReasonForFullDownloadAttempt
STARTUP_PATH_FLAG_STATE_UNKNOWN: StartupPathFlagState
STARTUP_PATH_FLAG_STATE_TENTATIVE: StartupPathFlagState
STARTUP_PATH_FLAG_STATE_ATTEMPTED: StartupPathFlagState
STARTUP_PATH_FLAG_STATE_COMMITTED: StartupPathFlagState
STARTUP_PATH_FLAG_STATE_FAILED: StartupPathFlagState
STARTUP_PATH_FLAG_STATE_DEFERRED: StartupPathFlagState
STARTUP_PATH_FLAG_STATE_SUSPENDED: StartupPathFlagState

class SessionInvariants(_message.Message):
    __slots__ = ("battlestar_windows_id", "os", "release", "cpu", "gpu", "disk", "memory", "locale", "hypervisor", "graphics", "motherboard", "machine_tier", "anti_tamper", "static_flags", "acquisition", "system_compatibility", "phenotype", "configuration", "user_client_session_state", "install_variant")
    BATTLESTAR_WINDOWS_ID_FIELD_NUMBER: _ClassVar[int]
    OS_FIELD_NUMBER: _ClassVar[int]
    RELEASE_FIELD_NUMBER: _ClassVar[int]
    CPU_FIELD_NUMBER: _ClassVar[int]
    GPU_FIELD_NUMBER: _ClassVar[int]
    DISK_FIELD_NUMBER: _ClassVar[int]
    MEMORY_FIELD_NUMBER: _ClassVar[int]
    LOCALE_FIELD_NUMBER: _ClassVar[int]
    HYPERVISOR_FIELD_NUMBER: _ClassVar[int]
    GRAPHICS_FIELD_NUMBER: _ClassVar[int]
    MOTHERBOARD_FIELD_NUMBER: _ClassVar[int]
    MACHINE_TIER_FIELD_NUMBER: _ClassVar[int]
    ANTI_TAMPER_FIELD_NUMBER: _ClassVar[int]
    STATIC_FLAGS_FIELD_NUMBER: _ClassVar[int]
    ACQUISITION_FIELD_NUMBER: _ClassVar[int]
    SYSTEM_COMPATIBILITY_FIELD_NUMBER: _ClassVar[int]
    PHENOTYPE_FIELD_NUMBER: _ClassVar[int]
    CONFIGURATION_FIELD_NUMBER: _ClassVar[int]
    USER_CLIENT_SESSION_STATE_FIELD_NUMBER: _ClassVar[int]
    INSTALL_VARIANT_FIELD_NUMBER: _ClassVar[int]
    battlestar_windows_id: str
    os: OSInvariants
    release: ReleaseInvariants
    cpu: CPUInvariants
    gpu: GPUInvariants
    disk: DiskInvariants
    memory: MemoryInvariants
    locale: LocaleInvariants
    hypervisor: HypervisorInvariants
    graphics: GraphicsInvariants
    motherboard: MotherboardInvariants
    machine_tier: MachineTier
    anti_tamper: AntiTamperInvariants
    static_flags: StaticFlagsInvariants
    acquisition: AcquisitionInvariants
    system_compatibility: SystemCompatibilityInvariants
    phenotype: PhenotypeInvariants
    configuration: ConfigurationInvariants
    user_client_session_state: UserClientSessionState
    install_variant: LoggedInstallVariant
    def __init__(self, battlestar_windows_id: _Optional[str] = ..., os: _Optional[_Union[OSInvariants, _Mapping]] = ..., release: _Optional[_Union[ReleaseInvariants, _Mapping]] = ..., cpu: _Optional[_Union[CPUInvariants, _Mapping]] = ..., gpu: _Optional[_Union[GPUInvariants, _Mapping]] = ..., disk: _Optional[_Union[DiskInvariants, _Mapping]] = ..., memory: _Optional[_Union[MemoryInvariants, _Mapping]] = ..., locale: _Optional[_Union[LocaleInvariants, _Mapping]] = ..., hypervisor: _Optional[_Union[HypervisorInvariants, _Mapping]] = ..., graphics: _Optional[_Union[GraphicsInvariants, _Mapping]] = ..., motherboard: _Optional[_Union[MotherboardInvariants, _Mapping]] = ..., machine_tier: _Optional[_Union[MachineTier, str]] = ..., anti_tamper: _Optional[_Union[AntiTamperInvariants, _Mapping]] = ..., static_flags: _Optional[_Union[StaticFlagsInvariants, _Mapping]] = ..., acquisition: _Optional[_Union[AcquisitionInvariants, _Mapping]] = ..., system_compatibility: _Optional[_Union[SystemCompatibilityInvariants, _Mapping]] = ..., phenotype: _Optional[_Union[PhenotypeInvariants, _Mapping]] = ..., configuration: _Optional[_Union[ConfigurationInvariants, _Mapping]] = ..., user_client_session_state: _Optional[_Union[UserClientSessionState, _Mapping]] = ..., install_variant: _Optional[_Union[LoggedInstallVariant, str]] = ...) -> None: ...

class GlobalState(_message.Message):
    __slots__ = ("live_games_state", "vm_snapshot_state", "emulator_refresh_rate", "onboarded_accounts", "updated_install_variant")
    LIVE_GAMES_STATE_FIELD_NUMBER: _ClassVar[int]
    VM_SNAPSHOT_STATE_FIELD_NUMBER: _ClassVar[int]
    EMULATOR_REFRESH_RATE_FIELD_NUMBER: _ClassVar[int]
    ONBOARDED_ACCOUNTS_FIELD_NUMBER: _ClassVar[int]
    UPDATED_INSTALL_VARIANT_FIELD_NUMBER: _ClassVar[int]
    live_games_state: LiveGamesState
    vm_snapshot_state: VmSnapshotState
    emulator_refresh_rate: int
    onboarded_accounts: int
    updated_install_variant: LoggedInstallVariant
    def __init__(self, live_games_state: _Optional[_Union[LiveGamesState, _Mapping]] = ..., vm_snapshot_state: _Optional[_Union[VmSnapshotState, _Mapping]] = ..., emulator_refresh_rate: _Optional[int] = ..., onboarded_accounts: _Optional[int] = ..., updated_install_variant: _Optional[_Union[LoggedInstallVariant, str]] = ...) -> None: ...

class LiveGamesState(_message.Message):
    __slots__ = ("live_games", "is_multi_window_enabled")
    LIVE_GAMES_FIELD_NUMBER: _ClassVar[int]
    IS_MULTI_WINDOW_ENABLED_FIELD_NUMBER: _ClassVar[int]
    live_games: _containers.RepeatedCompositeFieldContainer[LiveGame]
    is_multi_window_enabled: bool
    def __init__(self, live_games: _Optional[_Iterable[_Union[LiveGame, _Mapping]]] = ..., is_multi_window_enabled: _Optional[bool] = ...) -> None: ...

class LiveGame(_message.Message):
    __slots__ = ("game_session_id", "package_name", "maximum_fps_setting", "android_user_id")
    GAME_SESSION_ID_FIELD_NUMBER: _ClassVar[int]
    PACKAGE_NAME_FIELD_NUMBER: _ClassVar[int]
    MAXIMUM_FPS_SETTING_FIELD_NUMBER: _ClassVar[int]
    ANDROID_USER_ID_FIELD_NUMBER: _ClassVar[int]
    game_session_id: str
    package_name: str
    maximum_fps_setting: int
    android_user_id: int
    def __init__(self, game_session_id: _Optional[str] = ..., package_name: _Optional[str] = ..., maximum_fps_setting: _Optional[int] = ..., android_user_id: _Optional[int] = ...) -> None: ...

class VmSnapshotState(_message.Message):
    __slots__ = ("status",)
    class SnapshotStatus(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        SNAPSHOT_STATUS_UNKNOWN: _ClassVar[VmSnapshotState.SnapshotStatus]
        SNAPSHOT_STATUS_RESTORED: _ClassVar[VmSnapshotState.SnapshotStatus]
        SNAPSHOT_STATUS_NORMAL_BOOT: _ClassVar[VmSnapshotState.SnapshotStatus]
    SNAPSHOT_STATUS_UNKNOWN: VmSnapshotState.SnapshotStatus
    SNAPSHOT_STATUS_RESTORED: VmSnapshotState.SnapshotStatus
    SNAPSHOT_STATUS_NORMAL_BOOT: VmSnapshotState.SnapshotStatus
    STATUS_FIELD_NUMBER: _ClassVar[int]
    status: VmSnapshotState.SnapshotStatus
    def __init__(self, status: _Optional[_Union[VmSnapshotState.SnapshotStatus, str]] = ...) -> None: ...

class OSInvariants(_message.Message):
    __slots__ = ("os_version", "os_build")
    OS_VERSION_FIELD_NUMBER: _ClassVar[int]
    OS_BUILD_FIELD_NUMBER: _ClassVar[int]
    os_version: str
    os_build: str
    def __init__(self, os_version: _Optional[str] = ..., os_build: _Optional[str] = ...) -> None: ...

class ReleaseInvariants(_message.Message):
    __slots__ = ("app_version", "release_channel")
    APP_VERSION_FIELD_NUMBER: _ClassVar[int]
    RELEASE_CHANNEL_FIELD_NUMBER: _ClassVar[int]
    app_version: str
    release_channel: ReleaseChannel
    def __init__(self, app_version: _Optional[str] = ..., release_channel: _Optional[_Union[ReleaseChannel, str]] = ...) -> None: ...

class CPUInvariants(_message.Message):
    __slots__ = ("num_cores", "num_logical_processors", "thread_count", "cpu_manufacturer", "cpu_version", "initial_clock_speed_mhz", "max_clock_speed_mhz")
    NUM_CORES_FIELD_NUMBER: _ClassVar[int]
    NUM_LOGICAL_PROCESSORS_FIELD_NUMBER: _ClassVar[int]
    THREAD_COUNT_FIELD_NUMBER: _ClassVar[int]
    CPU_MANUFACTURER_FIELD_NUMBER: _ClassVar[int]
    CPU_VERSION_FIELD_NUMBER: _ClassVar[int]
    INITIAL_CLOCK_SPEED_MHZ_FIELD_NUMBER: _ClassVar[int]
    MAX_CLOCK_SPEED_MHZ_FIELD_NUMBER: _ClassVar[int]
    num_cores: int
    num_logical_processors: int
    thread_count: int
    cpu_manufacturer: str
    cpu_version: str
    initial_clock_speed_mhz: int
    max_clock_speed_mhz: int
    def __init__(self, num_cores: _Optional[int] = ..., num_logical_processors: _Optional[int] = ..., thread_count: _Optional[int] = ..., cpu_manufacturer: _Optional[str] = ..., cpu_version: _Optional[str] = ..., initial_clock_speed_mhz: _Optional[int] = ..., max_clock_speed_mhz: _Optional[int] = ...) -> None: ...

class GPUInvariants(_message.Message):
    __slots__ = ("gpu_name", "gpu_adapter_ram_bytes", "gpu_driver_version", "gpu_adapter_vram_bytes", "gpu_manufacturer", "gpu_driver_currentness")
    GPU_NAME_FIELD_NUMBER: _ClassVar[int]
    GPU_ADAPTER_RAM_BYTES_FIELD_NUMBER: _ClassVar[int]
    GPU_DRIVER_VERSION_FIELD_NUMBER: _ClassVar[int]
    GPU_ADAPTER_VRAM_BYTES_FIELD_NUMBER: _ClassVar[int]
    GPU_MANUFACTURER_FIELD_NUMBER: _ClassVar[int]
    GPU_DRIVER_CURRENTNESS_FIELD_NUMBER: _ClassVar[int]
    gpu_name: str
    gpu_adapter_ram_bytes: int
    gpu_driver_version: str
    gpu_adapter_vram_bytes: int
    gpu_manufacturer: str
    gpu_driver_currentness: GraphicsDriverCurrentness
    def __init__(self, gpu_name: _Optional[str] = ..., gpu_adapter_ram_bytes: _Optional[int] = ..., gpu_driver_version: _Optional[str] = ..., gpu_adapter_vram_bytes: _Optional[int] = ..., gpu_manufacturer: _Optional[str] = ..., gpu_driver_currentness: _Optional[_Union[GraphicsDriverCurrentness, str]] = ...) -> None: ...

class DiskInvariants(_message.Message):
    __slots__ = ("interface_type", "disk_size_bytes", "media_type")
    INTERFACE_TYPE_FIELD_NUMBER: _ClassVar[int]
    DISK_SIZE_BYTES_FIELD_NUMBER: _ClassVar[int]
    MEDIA_TYPE_FIELD_NUMBER: _ClassVar[int]
    interface_type: DiskInterfaceType
    disk_size_bytes: int
    media_type: DiskMediaType
    def __init__(self, interface_type: _Optional[_Union[DiskInterfaceType, str]] = ..., disk_size_bytes: _Optional[int] = ..., media_type: _Optional[_Union[DiskMediaType, str]] = ...) -> None: ...

class MemoryInvariants(_message.Message):
    __slots__ = ("memory_size_bytes", "clock_speed", "part_num", "system_managed_page_file")
    MEMORY_SIZE_BYTES_FIELD_NUMBER: _ClassVar[int]
    CLOCK_SPEED_FIELD_NUMBER: _ClassVar[int]
    PART_NUM_FIELD_NUMBER: _ClassVar[int]
    SYSTEM_MANAGED_PAGE_FILE_FIELD_NUMBER: _ClassVar[int]
    memory_size_bytes: int
    clock_speed: int
    part_num: str
    system_managed_page_file: bool
    def __init__(self, memory_size_bytes: _Optional[int] = ..., clock_speed: _Optional[int] = ..., part_num: _Optional[str] = ..., system_managed_page_file: _Optional[bool] = ...) -> None: ...

class LocaleInvariants(_message.Message):
    __slots__ = ("country_code", "language_code")
    COUNTRY_CODE_FIELD_NUMBER: _ClassVar[int]
    LANGUAGE_CODE_FIELD_NUMBER: _ClassVar[int]
    country_code: str
    language_code: str
    def __init__(self, country_code: _Optional[str] = ..., language_code: _Optional[str] = ...) -> None: ...

class HypervisorInvariants(_message.Message):
    __slots__ = ("hypervisor_type", "version")
    class HypervisorType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        UNKNOWN: _ClassVar[HypervisorInvariants.HypervisorType]
        WHPX: _ClassVar[HypervisorInvariants.HypervisorType]
        GHAXM: _ClassVar[HypervisorInvariants.HypervisorType]
    UNKNOWN: HypervisorInvariants.HypervisorType
    WHPX: HypervisorInvariants.HypervisorType
    GHAXM: HypervisorInvariants.HypervisorType
    HYPERVISOR_TYPE_FIELD_NUMBER: _ClassVar[int]
    VERSION_FIELD_NUMBER: _ClassVar[int]
    hypervisor_type: HypervisorInvariants.HypervisorType
    version: str
    def __init__(self, hypervisor_type: _Optional[_Union[HypervisorInvariants.HypervisorType, str]] = ..., version: _Optional[str] = ...) -> None: ...

class GraphicsInvariants(_message.Message):
    __slots__ = ("backend_api_type", "graphics_stack_override", "hw_gpu_scheduler")
    BACKEND_API_TYPE_FIELD_NUMBER: _ClassVar[int]
    GRAPHICS_STACK_OVERRIDE_FIELD_NUMBER: _ClassVar[int]
    HW_GPU_SCHEDULER_FIELD_NUMBER: _ClassVar[int]
    backend_api_type: GraphicsApiType
    graphics_stack_override: bool
    hw_gpu_scheduler: bool
    def __init__(self, backend_api_type: _Optional[_Union[GraphicsApiType, str]] = ..., graphics_stack_override: _Optional[bool] = ..., hw_gpu_scheduler: _Optional[bool] = ...) -> None: ...

class MotherboardInvariants(_message.Message):
    __slots__ = ("manufacturer", "product")
    MANUFACTURER_FIELD_NUMBER: _ClassVar[int]
    PRODUCT_FIELD_NUMBER: _ClassVar[int]
    manufacturer: str
    product: str
    def __init__(self, manufacturer: _Optional[str] = ..., product: _Optional[str] = ...) -> None: ...

class AntiTamperInvariants(_message.Message):
    __slots__ = ("challenges_enabled",)
    CHALLENGES_ENABLED_FIELD_NUMBER: _ClassVar[int]
    challenges_enabled: bool
    def __init__(self, challenges_enabled: _Optional[bool] = ...) -> None: ...

class PhenotypeInvariants(_message.Message):
    __slots__ = ("overrides_applied",)
    OVERRIDES_APPLIED_FIELD_NUMBER: _ClassVar[int]
    overrides_applied: bool
    def __init__(self, overrides_applied: _Optional[bool] = ...) -> None: ...

class StaticFlagsInvariants(_message.Message):
    __slots__ = ("enabled_static_flag_names",)
    ENABLED_STATIC_FLAG_NAMES_FIELD_NUMBER: _ClassVar[int]
    enabled_static_flag_names: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, enabled_static_flag_names: _Optional[_Iterable[str]] = ...) -> None: ...

class AcquisitionInvariants(_message.Message):
    __slots__ = ("acquisition_source", "pcid", "referrer_package", "referrer_campaign_parameters", "top_of_funnel_date", "game_package_name")
    ACQUISITION_SOURCE_FIELD_NUMBER: _ClassVar[int]
    PCID_FIELD_NUMBER: _ClassVar[int]
    REFERRER_PACKAGE_FIELD_NUMBER: _ClassVar[int]
    REFERRER_CAMPAIGN_PARAMETERS_FIELD_NUMBER: _ClassVar[int]
    TOP_OF_FUNNEL_DATE_FIELD_NUMBER: _ClassVar[int]
    GAME_PACKAGE_NAME_FIELD_NUMBER: _ClassVar[int]
    acquisition_source: AcquisitionSource
    pcid: str
    referrer_package: str
    referrer_campaign_parameters: str
    top_of_funnel_date: int
    game_package_name: str
    def __init__(self, acquisition_source: _Optional[_Union[AcquisitionSource, str]] = ..., pcid: _Optional[str] = ..., referrer_package: _Optional[str] = ..., referrer_campaign_parameters: _Optional[str] = ..., top_of_funnel_date: _Optional[int] = ..., game_package_name: _Optional[str] = ...) -> None: ...

class SystemCompatibilityInvariants(_message.Message):
    __slots__ = ("incompatible_software",)
    class IncompatibleSoftware(_message.Message):
        __slots__ = ("antivirus_avast", "antivirus_avg", "antivirus_avast_is_recent", "antivirus_avg_is_recent")
        ANTIVIRUS_AVAST_FIELD_NUMBER: _ClassVar[int]
        ANTIVIRUS_AVG_FIELD_NUMBER: _ClassVar[int]
        ANTIVIRUS_AVAST_IS_RECENT_FIELD_NUMBER: _ClassVar[int]
        ANTIVIRUS_AVG_IS_RECENT_FIELD_NUMBER: _ClassVar[int]
        antivirus_avast: bool
        antivirus_avg: bool
        antivirus_avast_is_recent: bool
        antivirus_avg_is_recent: bool
        def __init__(self, antivirus_avast: _Optional[bool] = ..., antivirus_avg: _Optional[bool] = ..., antivirus_avast_is_recent: _Optional[bool] = ..., antivirus_avg_is_recent: _Optional[bool] = ...) -> None: ...
    INCOMPATIBLE_SOFTWARE_FIELD_NUMBER: _ClassVar[int]
    incompatible_software: SystemCompatibilityInvariants.IncompatibleSoftware
    def __init__(self, incompatible_software: _Optional[_Union[SystemCompatibilityInvariants.IncompatibleSoftware, _Mapping]] = ...) -> None: ...

class ConfigurationInvariants(_message.Message):
    __slots__ = ("installer_folder_type", "install_in_system_drive")
    INSTALLER_FOLDER_TYPE_FIELD_NUMBER: _ClassVar[int]
    INSTALL_IN_SYSTEM_DRIVE_FIELD_NUMBER: _ClassVar[int]
    installer_folder_type: BattlestarInstallerFolderType
    install_in_system_drive: bool
    def __init__(self, installer_folder_type: _Optional[_Union[BattlestarInstallerFolderType, str]] = ..., install_in_system_drive: _Optional[bool] = ...) -> None: ...

class UserClientSessionState(_message.Message):
    __slots__ = ("was_device_previously_onboarded", "was_user_previously_onboarded")
    WAS_DEVICE_PREVIOUSLY_ONBOARDED_FIELD_NUMBER: _ClassVar[int]
    WAS_USER_PREVIOUSLY_ONBOARDED_FIELD_NUMBER: _ClassVar[int]
    was_device_previously_onboarded: bool
    was_user_previously_onboarded: bool
    def __init__(self, was_device_previously_onboarded: _Optional[bool] = ..., was_user_previously_onboarded: _Optional[bool] = ...) -> None: ...

class RecordDetails(_message.Message):
    __slots__ = ("event_descriptor", "metric_value", "histogram_buckets", "high_frequency_count", "package_details", "crash_details", "hw_details", "phenotype_details", "app_install_details", "system_compatibility_details", "emulator_exit_details", "emulator_child_process_exit_details", "wave_format_details", "memory_allocation_details", "power_source_details", "statistics", "system_network_details", "vulkan_details", "emulator_dll_details", "emulator_child_process_details", "ts_execution_details", "gpu_memory_details", "vulkan_out_of_memory_details", "emulator_state_details", "emulator_launch_details", "audio_hal_smoothness_details", "game_session_details", "texture_details", "vulkan_error_details", "tsc_offset_details", "server_notification_details", "self_audit_execution_details", "self_audit_session_details", "partner_tracking_details", "installer_details", "guest_psi_details", "game_launch_details", "blue_screen_details", "compatibility_state_details", "emulator_frame_time_details", "deep_link_details", "vm_snapshot_failure_details", "android_notification_details", "shortcut_lifecycle_details", "google_updater_details", "generic_notification_details", "battlestar_update_details", "nexus_eligibility_details", "bss_identity_details", "haxm_vm_metrics_details", "haxm_vcpu_metrics_details", "guest_display_timing_metrics", "guest_display_failure_details", "flex_memory_synchronize_details", "client_state_details", "vm_snapshot_details", "problematic_package_details", "dpapi_error_details", "bss_sign_in_details", "secure_env_error_details", "bss_accounts_details", "guest_display_details", "game_referrer_details", "navi_session_details", "android_boot_details", "app_launcher_details", "native_cpu_info_diff_details", "feedback_submission_details", "system_component_details", "ppm_command_details", "ppm_error_details", "native_disk_info_diff_details", "purchase_details", "pc_game_exit_details", "gateway_rpc_error_details", "userdata_preparation_details", "guest_disk_details", "input_map_details", "background_trace_triggered_details", "secure_env_key_details", "session_token_retrieval_details", "startup_path_flag_state_details", "startup_path_all_flags_details", "gpu_retrieval_details", "recovery_dialog_details", "pmi_update_details", "guest_intent_details", "dpapi_retry_details", "host_disk_space_details")
    EVENT_DESCRIPTOR_FIELD_NUMBER: _ClassVar[int]
    METRIC_VALUE_FIELD_NUMBER: _ClassVar[int]
    HISTOGRAM_BUCKETS_FIELD_NUMBER: _ClassVar[int]
    HIGH_FREQUENCY_COUNT_FIELD_NUMBER: _ClassVar[int]
    PACKAGE_DETAILS_FIELD_NUMBER: _ClassVar[int]
    CRASH_DETAILS_FIELD_NUMBER: _ClassVar[int]
    HW_DETAILS_FIELD_NUMBER: _ClassVar[int]
    PHENOTYPE_DETAILS_FIELD_NUMBER: _ClassVar[int]
    APP_INSTALL_DETAILS_FIELD_NUMBER: _ClassVar[int]
    SYSTEM_COMPATIBILITY_DETAILS_FIELD_NUMBER: _ClassVar[int]
    EMULATOR_EXIT_DETAILS_FIELD_NUMBER: _ClassVar[int]
    EMULATOR_CHILD_PROCESS_EXIT_DETAILS_FIELD_NUMBER: _ClassVar[int]
    WAVE_FORMAT_DETAILS_FIELD_NUMBER: _ClassVar[int]
    MEMORY_ALLOCATION_DETAILS_FIELD_NUMBER: _ClassVar[int]
    POWER_SOURCE_DETAILS_FIELD_NUMBER: _ClassVar[int]
    STATISTICS_FIELD_NUMBER: _ClassVar[int]
    SYSTEM_NETWORK_DETAILS_FIELD_NUMBER: _ClassVar[int]
    VULKAN_DETAILS_FIELD_NUMBER: _ClassVar[int]
    EMULATOR_DLL_DETAILS_FIELD_NUMBER: _ClassVar[int]
    EMULATOR_CHILD_PROCESS_DETAILS_FIELD_NUMBER: _ClassVar[int]
    TS_EXECUTION_DETAILS_FIELD_NUMBER: _ClassVar[int]
    GPU_MEMORY_DETAILS_FIELD_NUMBER: _ClassVar[int]
    VULKAN_OUT_OF_MEMORY_DETAILS_FIELD_NUMBER: _ClassVar[int]
    EMULATOR_STATE_DETAILS_FIELD_NUMBER: _ClassVar[int]
    EMULATOR_LAUNCH_DETAILS_FIELD_NUMBER: _ClassVar[int]
    AUDIO_HAL_SMOOTHNESS_DETAILS_FIELD_NUMBER: _ClassVar[int]
    GAME_SESSION_DETAILS_FIELD_NUMBER: _ClassVar[int]
    TEXTURE_DETAILS_FIELD_NUMBER: _ClassVar[int]
    VULKAN_ERROR_DETAILS_FIELD_NUMBER: _ClassVar[int]
    TSC_OFFSET_DETAILS_FIELD_NUMBER: _ClassVar[int]
    SERVER_NOTIFICATION_DETAILS_FIELD_NUMBER: _ClassVar[int]
    SELF_AUDIT_EXECUTION_DETAILS_FIELD_NUMBER: _ClassVar[int]
    SELF_AUDIT_SESSION_DETAILS_FIELD_NUMBER: _ClassVar[int]
    PARTNER_TRACKING_DETAILS_FIELD_NUMBER: _ClassVar[int]
    INSTALLER_DETAILS_FIELD_NUMBER: _ClassVar[int]
    GUEST_PSI_DETAILS_FIELD_NUMBER: _ClassVar[int]
    GAME_LAUNCH_DETAILS_FIELD_NUMBER: _ClassVar[int]
    BLUE_SCREEN_DETAILS_FIELD_NUMBER: _ClassVar[int]
    COMPATIBILITY_STATE_DETAILS_FIELD_NUMBER: _ClassVar[int]
    EMULATOR_FRAME_TIME_DETAILS_FIELD_NUMBER: _ClassVar[int]
    DEEP_LINK_DETAILS_FIELD_NUMBER: _ClassVar[int]
    VM_SNAPSHOT_FAILURE_DETAILS_FIELD_NUMBER: _ClassVar[int]
    ANDROID_NOTIFICATION_DETAILS_FIELD_NUMBER: _ClassVar[int]
    SHORTCUT_LIFECYCLE_DETAILS_FIELD_NUMBER: _ClassVar[int]
    GOOGLE_UPDATER_DETAILS_FIELD_NUMBER: _ClassVar[int]
    GENERIC_NOTIFICATION_DETAILS_FIELD_NUMBER: _ClassVar[int]
    BATTLESTAR_UPDATE_DETAILS_FIELD_NUMBER: _ClassVar[int]
    NEXUS_ELIGIBILITY_DETAILS_FIELD_NUMBER: _ClassVar[int]
    BSS_IDENTITY_DETAILS_FIELD_NUMBER: _ClassVar[int]
    HAXM_VM_METRICS_DETAILS_FIELD_NUMBER: _ClassVar[int]
    HAXM_VCPU_METRICS_DETAILS_FIELD_NUMBER: _ClassVar[int]
    GUEST_DISPLAY_TIMING_METRICS_FIELD_NUMBER: _ClassVar[int]
    GUEST_DISPLAY_FAILURE_DETAILS_FIELD_NUMBER: _ClassVar[int]
    FLEX_MEMORY_SYNCHRONIZE_DETAILS_FIELD_NUMBER: _ClassVar[int]
    CLIENT_STATE_DETAILS_FIELD_NUMBER: _ClassVar[int]
    VM_SNAPSHOT_DETAILS_FIELD_NUMBER: _ClassVar[int]
    PROBLEMATIC_PACKAGE_DETAILS_FIELD_NUMBER: _ClassVar[int]
    DPAPI_ERROR_DETAILS_FIELD_NUMBER: _ClassVar[int]
    BSS_SIGN_IN_DETAILS_FIELD_NUMBER: _ClassVar[int]
    SECURE_ENV_ERROR_DETAILS_FIELD_NUMBER: _ClassVar[int]
    BSS_ACCOUNTS_DETAILS_FIELD_NUMBER: _ClassVar[int]
    GUEST_DISPLAY_DETAILS_FIELD_NUMBER: _ClassVar[int]
    GAME_REFERRER_DETAILS_FIELD_NUMBER: _ClassVar[int]
    NAVI_SESSION_DETAILS_FIELD_NUMBER: _ClassVar[int]
    ANDROID_BOOT_DETAILS_FIELD_NUMBER: _ClassVar[int]
    APP_LAUNCHER_DETAILS_FIELD_NUMBER: _ClassVar[int]
    NATIVE_CPU_INFO_DIFF_DETAILS_FIELD_NUMBER: _ClassVar[int]
    FEEDBACK_SUBMISSION_DETAILS_FIELD_NUMBER: _ClassVar[int]
    SYSTEM_COMPONENT_DETAILS_FIELD_NUMBER: _ClassVar[int]
    PPM_COMMAND_DETAILS_FIELD_NUMBER: _ClassVar[int]
    PPM_ERROR_DETAILS_FIELD_NUMBER: _ClassVar[int]
    NATIVE_DISK_INFO_DIFF_DETAILS_FIELD_NUMBER: _ClassVar[int]
    PURCHASE_DETAILS_FIELD_NUMBER: _ClassVar[int]
    PC_GAME_EXIT_DETAILS_FIELD_NUMBER: _ClassVar[int]
    GATEWAY_RPC_ERROR_DETAILS_FIELD_NUMBER: _ClassVar[int]
    USERDATA_PREPARATION_DETAILS_FIELD_NUMBER: _ClassVar[int]
    GUEST_DISK_DETAILS_FIELD_NUMBER: _ClassVar[int]
    INPUT_MAP_DETAILS_FIELD_NUMBER: _ClassVar[int]
    BACKGROUND_TRACE_TRIGGERED_DETAILS_FIELD_NUMBER: _ClassVar[int]
    SECURE_ENV_KEY_DETAILS_FIELD_NUMBER: _ClassVar[int]
    SESSION_TOKEN_RETRIEVAL_DETAILS_FIELD_NUMBER: _ClassVar[int]
    STARTUP_PATH_FLAG_STATE_DETAILS_FIELD_NUMBER: _ClassVar[int]
    STARTUP_PATH_ALL_FLAGS_DETAILS_FIELD_NUMBER: _ClassVar[int]
    GPU_RETRIEVAL_DETAILS_FIELD_NUMBER: _ClassVar[int]
    RECOVERY_DIALOG_DETAILS_FIELD_NUMBER: _ClassVar[int]
    PMI_UPDATE_DETAILS_FIELD_NUMBER: _ClassVar[int]
    GUEST_INTENT_DETAILS_FIELD_NUMBER: _ClassVar[int]
    DPAPI_RETRY_DETAILS_FIELD_NUMBER: _ClassVar[int]
    HOST_DISK_SPACE_DETAILS_FIELD_NUMBER: _ClassVar[int]
    event_descriptor: int
    metric_value: int
    histogram_buckets: _containers.RepeatedCompositeFieldContainer[HistogramBucket]
    high_frequency_count: int
    package_details: PackageDetails
    crash_details: CrashDetails
    hw_details: HwDetails
    phenotype_details: PhenotypeDetails
    app_install_details: AppInstallDetails
    system_compatibility_details: SystemCompatibilityDetails
    emulator_exit_details: EmulatorExitDetails
    emulator_child_process_exit_details: EmulatorChildProcessExitDetails
    wave_format_details: WaveFormatDetails
    memory_allocation_details: MemoryAllocationDetails
    power_source_details: PowerSourceDetails
    statistics: Statistics
    system_network_details: SystemNetworkDetails
    vulkan_details: VulkanDetails
    emulator_dll_details: EmulatorDllDetails
    emulator_child_process_details: EmulatorChildProcessDetails
    ts_execution_details: TSExecutionDetails
    gpu_memory_details: GpuMemoryDetails
    vulkan_out_of_memory_details: VulkanOutOfMemoryDetails
    emulator_state_details: EmulatorStateDetails
    emulator_launch_details: EmulatorLaunchDetails
    audio_hal_smoothness_details: AudioHalSmoothnessDetails
    game_session_details: GameSessionDetails
    texture_details: TextureDetails
    vulkan_error_details: VulkanErrorDetails
    tsc_offset_details: TscOffsetDetails
    server_notification_details: ServerNotificationDetails
    self_audit_execution_details: SelfAuditExecutionDetails
    self_audit_session_details: SelfAuditTestSessionDetails
    partner_tracking_details: PartnerTrackingDetails
    installer_details: BattlestarInstallerDetails
    guest_psi_details: GuestPsiDetails
    game_launch_details: GameLaunchDetails
    blue_screen_details: BlueScreenDetails
    compatibility_state_details: CompatibilityStateDetails
    emulator_frame_time_details: EmulatorFrameTimeDetails
    deep_link_details: DeepLinkDetails
    vm_snapshot_failure_details: VmSnapshotFailureDetails
    android_notification_details: AndroidNotificationDetails
    shortcut_lifecycle_details: ShortcutLifecycleDetails
    google_updater_details: GoogleUpdaterDetails
    generic_notification_details: GenericNotificationDetails
    battlestar_update_details: BattlestarUpdateDetails
    nexus_eligibility_details: NexusEligibilityDetails
    bss_identity_details: BssIdentityDetails
    haxm_vm_metrics_details: HaxmVmMetricsDetails
    haxm_vcpu_metrics_details: HaxmVcpuMetricsDetails
    guest_display_timing_metrics: GuestDisplayTimingMetrics
    guest_display_failure_details: GuestDisplayFailureDetails
    flex_memory_synchronize_details: FlexMemorySynchronizeDetails
    client_state_details: ClientStateDetails
    vm_snapshot_details: VmSnapshotDetails
    problematic_package_details: ProblematicPackageDialogDetails
    dpapi_error_details: DpapiErrorDetails
    bss_sign_in_details: BssSignInDetails
    secure_env_error_details: SecureEnvErrorDetails
    bss_accounts_details: BssAccountsDetails
    guest_display_details: GuestDisplayDetails
    game_referrer_details: GameReferrerDetails
    navi_session_details: NaviSessionDetails
    android_boot_details: AndroidBootDetails
    app_launcher_details: AppLauncherDetails
    native_cpu_info_diff_details: NativeCpuInfoDiffDetails
    feedback_submission_details: FeedbackSubmissionDetails
    system_component_details: SystemComponentDetails
    ppm_command_details: PpmCommandDetails
    ppm_error_details: PpmErrorDetails
    native_disk_info_diff_details: NativeDiskInfoDiffDetails
    purchase_details: PurchaseDetails
    pc_game_exit_details: PcGameExitDetails
    gateway_rpc_error_details: GatewayRpcErrorDetails
    userdata_preparation_details: UserdataPreparationDetails
    guest_disk_details: GuestDiskDetails
    input_map_details: InputMapDetails
    background_trace_triggered_details: BackgroundTraceTriggeredDetails
    secure_env_key_details: SecureEnvKeyDetails
    session_token_retrieval_details: SessionTokenRetrievalDetails
    startup_path_flag_state_details: StartupPathFlagStateDetails
    startup_path_all_flags_details: StartupPathAllFlagsDetails
    gpu_retrieval_details: GpuRetrievalDetails
    recovery_dialog_details: RecoveryDialogDetails
    pmi_update_details: PmiUpdateDetails
    guest_intent_details: GuestIntentDetails
    dpapi_retry_details: DpapiRetryDetails
    host_disk_space_details: HostDiskSpaceDetails
    def __init__(self, event_descriptor: _Optional[int] = ..., metric_value: _Optional[int] = ..., histogram_buckets: _Optional[_Iterable[_Union[HistogramBucket, _Mapping]]] = ..., high_frequency_count: _Optional[int] = ..., package_details: _Optional[_Union[PackageDetails, _Mapping]] = ..., crash_details: _Optional[_Union[CrashDetails, _Mapping]] = ..., hw_details: _Optional[_Union[HwDetails, _Mapping]] = ..., phenotype_details: _Optional[_Union[PhenotypeDetails, _Mapping]] = ..., app_install_details: _Optional[_Union[AppInstallDetails, _Mapping]] = ..., system_compatibility_details: _Optional[_Union[SystemCompatibilityDetails, _Mapping]] = ..., emulator_exit_details: _Optional[_Union[EmulatorExitDetails, _Mapping]] = ..., emulator_child_process_exit_details: _Optional[_Union[EmulatorChildProcessExitDetails, _Mapping]] = ..., wave_format_details: _Optional[_Union[WaveFormatDetails, _Mapping]] = ..., memory_allocation_details: _Optional[_Union[MemoryAllocationDetails, _Mapping]] = ..., power_source_details: _Optional[_Union[PowerSourceDetails, _Mapping]] = ..., statistics: _Optional[_Union[Statistics, _Mapping]] = ..., system_network_details: _Optional[_Union[SystemNetworkDetails, _Mapping]] = ..., vulkan_details: _Optional[_Union[VulkanDetails, _Mapping]] = ..., emulator_dll_details: _Optional[_Union[EmulatorDllDetails, _Mapping]] = ..., emulator_child_process_details: _Optional[_Union[EmulatorChildProcessDetails, _Mapping]] = ..., ts_execution_details: _Optional[_Union[TSExecutionDetails, _Mapping]] = ..., gpu_memory_details: _Optional[_Union[GpuMemoryDetails, _Mapping]] = ..., vulkan_out_of_memory_details: _Optional[_Union[VulkanOutOfMemoryDetails, _Mapping]] = ..., emulator_state_details: _Optional[_Union[EmulatorStateDetails, _Mapping]] = ..., emulator_launch_details: _Optional[_Union[EmulatorLaunchDetails, _Mapping]] = ..., audio_hal_smoothness_details: _Optional[_Union[AudioHalSmoothnessDetails, _Mapping]] = ..., game_session_details: _Optional[_Union[GameSessionDetails, _Mapping]] = ..., texture_details: _Optional[_Union[TextureDetails, _Mapping]] = ..., vulkan_error_details: _Optional[_Union[VulkanErrorDetails, _Mapping]] = ..., tsc_offset_details: _Optional[_Union[TscOffsetDetails, _Mapping]] = ..., server_notification_details: _Optional[_Union[ServerNotificationDetails, _Mapping]] = ..., self_audit_execution_details: _Optional[_Union[SelfAuditExecutionDetails, _Mapping]] = ..., self_audit_session_details: _Optional[_Union[SelfAuditTestSessionDetails, _Mapping]] = ..., partner_tracking_details: _Optional[_Union[PartnerTrackingDetails, _Mapping]] = ..., installer_details: _Optional[_Union[BattlestarInstallerDetails, _Mapping]] = ..., guest_psi_details: _Optional[_Union[GuestPsiDetails, _Mapping]] = ..., game_launch_details: _Optional[_Union[GameLaunchDetails, _Mapping]] = ..., blue_screen_details: _Optional[_Union[BlueScreenDetails, _Mapping]] = ..., compatibility_state_details: _Optional[_Union[CompatibilityStateDetails, _Mapping]] = ..., emulator_frame_time_details: _Optional[_Union[EmulatorFrameTimeDetails, _Mapping]] = ..., deep_link_details: _Optional[_Union[DeepLinkDetails, _Mapping]] = ..., vm_snapshot_failure_details: _Optional[_Union[VmSnapshotFailureDetails, _Mapping]] = ..., android_notification_details: _Optional[_Union[AndroidNotificationDetails, _Mapping]] = ..., shortcut_lifecycle_details: _Optional[_Union[ShortcutLifecycleDetails, _Mapping]] = ..., google_updater_details: _Optional[_Union[GoogleUpdaterDetails, _Mapping]] = ..., generic_notification_details: _Optional[_Union[GenericNotificationDetails, _Mapping]] = ..., battlestar_update_details: _Optional[_Union[BattlestarUpdateDetails, _Mapping]] = ..., nexus_eligibility_details: _Optional[_Union[NexusEligibilityDetails, _Mapping]] = ..., bss_identity_details: _Optional[_Union[BssIdentityDetails, _Mapping]] = ..., haxm_vm_metrics_details: _Optional[_Union[HaxmVmMetricsDetails, _Mapping]] = ..., haxm_vcpu_metrics_details: _Optional[_Union[HaxmVcpuMetricsDetails, _Mapping]] = ..., guest_display_timing_metrics: _Optional[_Union[GuestDisplayTimingMetrics, _Mapping]] = ..., guest_display_failure_details: _Optional[_Union[GuestDisplayFailureDetails, _Mapping]] = ..., flex_memory_synchronize_details: _Optional[_Union[FlexMemorySynchronizeDetails, _Mapping]] = ..., client_state_details: _Optional[_Union[ClientStateDetails, _Mapping]] = ..., vm_snapshot_details: _Optional[_Union[VmSnapshotDetails, _Mapping]] = ..., problematic_package_details: _Optional[_Union[ProblematicPackageDialogDetails, _Mapping]] = ..., dpapi_error_details: _Optional[_Union[DpapiErrorDetails, _Mapping]] = ..., bss_sign_in_details: _Optional[_Union[BssSignInDetails, _Mapping]] = ..., secure_env_error_details: _Optional[_Union[SecureEnvErrorDetails, _Mapping]] = ..., bss_accounts_details: _Optional[_Union[BssAccountsDetails, _Mapping]] = ..., guest_display_details: _Optional[_Union[GuestDisplayDetails, _Mapping]] = ..., game_referrer_details: _Optional[_Union[GameReferrerDetails, _Mapping]] = ..., navi_session_details: _Optional[_Union[NaviSessionDetails, _Mapping]] = ..., android_boot_details: _Optional[_Union[AndroidBootDetails, _Mapping]] = ..., app_launcher_details: _Optional[_Union[AppLauncherDetails, _Mapping]] = ..., native_cpu_info_diff_details: _Optional[_Union[NativeCpuInfoDiffDetails, _Mapping]] = ..., feedback_submission_details: _Optional[_Union[FeedbackSubmissionDetails, _Mapping]] = ..., system_component_details: _Optional[_Union[SystemComponentDetails, _Mapping]] = ..., ppm_command_details: _Optional[_Union[PpmCommandDetails, _Mapping]] = ..., ppm_error_details: _Optional[_Union[PpmErrorDetails, _Mapping]] = ..., native_disk_info_diff_details: _Optional[_Union[NativeDiskInfoDiffDetails, _Mapping]] = ..., purchase_details: _Optional[_Union[PurchaseDetails, _Mapping]] = ..., pc_game_exit_details: _Optional[_Union[PcGameExitDetails, _Mapping]] = ..., gateway_rpc_error_details: _Optional[_Union[GatewayRpcErrorDetails, _Mapping]] = ..., userdata_preparation_details: _Optional[_Union[UserdataPreparationDetails, _Mapping]] = ..., guest_disk_details: _Optional[_Union[GuestDiskDetails, _Mapping]] = ..., input_map_details: _Optional[_Union[InputMapDetails, _Mapping]] = ..., background_trace_triggered_details: _Optional[_Union[BackgroundTraceTriggeredDetails, _Mapping]] = ..., secure_env_key_details: _Optional[_Union[SecureEnvKeyDetails, _Mapping]] = ..., session_token_retrieval_details: _Optional[_Union[SessionTokenRetrievalDetails, _Mapping]] = ..., startup_path_flag_state_details: _Optional[_Union[StartupPathFlagStateDetails, _Mapping]] = ..., startup_path_all_flags_details: _Optional[_Union[StartupPathAllFlagsDetails, _Mapping]] = ..., gpu_retrieval_details: _Optional[_Union[GpuRetrievalDetails, _Mapping]] = ..., recovery_dialog_details: _Optional[_Union[RecoveryDialogDetails, _Mapping]] = ..., pmi_update_details: _Optional[_Union[PmiUpdateDetails, _Mapping]] = ..., guest_intent_details: _Optional[_Union[GuestIntentDetails, _Mapping]] = ..., dpapi_retry_details: _Optional[_Union[DpapiRetryDetails, _Mapping]] = ..., host_disk_space_details: _Optional[_Union[HostDiskSpaceDetails, _Mapping]] = ...) -> None: ...

class BackgroundTraceTriggeredDetails(_message.Message):
    __slots__ = ("metrics", "time_since_session_start_ms")
    class PerformanceMetrics(_message.Message):
        __slots__ = ("duration_sec", "fps", "weighted_consistency", "p99_frame_delay_ms")
        DURATION_SEC_FIELD_NUMBER: _ClassVar[int]
        FPS_FIELD_NUMBER: _ClassVar[int]
        WEIGHTED_CONSISTENCY_FIELD_NUMBER: _ClassVar[int]
        P99_FRAME_DELAY_MS_FIELD_NUMBER: _ClassVar[int]
        duration_sec: int
        fps: float
        weighted_consistency: float
        p99_frame_delay_ms: float
        def __init__(self, duration_sec: _Optional[int] = ..., fps: _Optional[float] = ..., weighted_consistency: _Optional[float] = ..., p99_frame_delay_ms: _Optional[float] = ...) -> None: ...
    METRICS_FIELD_NUMBER: _ClassVar[int]
    TIME_SINCE_SESSION_START_MS_FIELD_NUMBER: _ClassVar[int]
    metrics: _containers.RepeatedCompositeFieldContainer[BackgroundTraceTriggeredDetails.PerformanceMetrics]
    time_since_session_start_ms: int
    def __init__(self, metrics: _Optional[_Iterable[_Union[BackgroundTraceTriggeredDetails.PerformanceMetrics, _Mapping]]] = ..., time_since_session_start_ms: _Optional[int] = ...) -> None: ...

class SessionTokenRetrievalDetails(_message.Message):
    __slots__ = ("source", "elapsed_time_ms")
    class Source(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        SOURCE_UNKNOWN: _ClassVar[SessionTokenRetrievalDetails.Source]
        SOURCE_LAUNCH_DMI_GAME: _ClassVar[SessionTokenRetrievalDetails.Source]
        SOURCE_LAUNCH_DMI_GAME_INSTALLER: _ClassVar[SessionTokenRetrievalDetails.Source]
        SOURCE_LAUNCH_PMI_GAME: _ClassVar[SessionTokenRetrievalDetails.Source]
    SOURCE_UNKNOWN: SessionTokenRetrievalDetails.Source
    SOURCE_LAUNCH_DMI_GAME: SessionTokenRetrievalDetails.Source
    SOURCE_LAUNCH_DMI_GAME_INSTALLER: SessionTokenRetrievalDetails.Source
    SOURCE_LAUNCH_PMI_GAME: SessionTokenRetrievalDetails.Source
    SOURCE_FIELD_NUMBER: _ClassVar[int]
    ELAPSED_TIME_MS_FIELD_NUMBER: _ClassVar[int]
    source: SessionTokenRetrievalDetails.Source
    elapsed_time_ms: int
    def __init__(self, source: _Optional[_Union[SessionTokenRetrievalDetails.Source, str]] = ..., elapsed_time_ms: _Optional[int] = ...) -> None: ...

class InputMapDetails(_message.Message):
    __slots__ = ("active_map", "provided_map")
    class Origin(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        UNKNOWN: _ClassVar[InputMapDetails.Origin]
        NONE: _ClassVar[InputMapDetails.Origin]
        USER_CREATED: _ClassVar[InputMapDetails.Origin]
        GOOGLE_DEFAULT: _ClassVar[InputMapDetails.Origin]
        GOOGLE_MODIFIED: _ClassVar[InputMapDetails.Origin]
        DEVELOPER_DEFAULT: _ClassVar[InputMapDetails.Origin]
        DEVELOPER_MODIFIED: _ClassVar[InputMapDetails.Origin]
        UNIDENTIFIED: _ClassVar[InputMapDetails.Origin]
        UNIDENTIFIED_MODIFIED: _ClassVar[InputMapDetails.Origin]
    UNKNOWN: InputMapDetails.Origin
    NONE: InputMapDetails.Origin
    USER_CREATED: InputMapDetails.Origin
    GOOGLE_DEFAULT: InputMapDetails.Origin
    GOOGLE_MODIFIED: InputMapDetails.Origin
    DEVELOPER_DEFAULT: InputMapDetails.Origin
    DEVELOPER_MODIFIED: InputMapDetails.Origin
    UNIDENTIFIED: InputMapDetails.Origin
    UNIDENTIFIED_MODIFIED: InputMapDetails.Origin
    class InputMapStatus(_message.Message):
        __slots__ = ("present", "origin", "has_remapped_controls")
        PRESENT_FIELD_NUMBER: _ClassVar[int]
        ORIGIN_FIELD_NUMBER: _ClassVar[int]
        HAS_REMAPPED_CONTROLS_FIELD_NUMBER: _ClassVar[int]
        present: bool
        origin: InputMapDetails.Origin
        has_remapped_controls: bool
        def __init__(self, present: _Optional[bool] = ..., origin: _Optional[_Union[InputMapDetails.Origin, str]] = ..., has_remapped_controls: _Optional[bool] = ...) -> None: ...
    ACTIVE_MAP_FIELD_NUMBER: _ClassVar[int]
    PROVIDED_MAP_FIELD_NUMBER: _ClassVar[int]
    active_map: InputMapDetails.InputMapStatus
    provided_map: InputMapDetails.InputMapStatus
    def __init__(self, active_map: _Optional[_Union[InputMapDetails.InputMapStatus, _Mapping]] = ..., provided_map: _Optional[_Union[InputMapDetails.InputMapStatus, _Mapping]] = ...) -> None: ...

class NaviSessionDetails(_message.Message):
    __slots__ = ("window_title",)
    WINDOW_TITLE_FIELD_NUMBER: _ClassVar[int]
    window_title: str
    def __init__(self, window_title: _Optional[str] = ...) -> None: ...

class SecureEnvKeyDetails(_message.Message):
    __slots__ = ("backup_status",)
    class BackupStatus(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        BACKUP_STATUS_UNSPECIFIED: _ClassVar[SecureEnvKeyDetails.BackupStatus]
        BACKUP_STATUS_NOT_BACKED_UP: _ClassVar[SecureEnvKeyDetails.BackupStatus]
        BACKUP_STATUS_BACKED_UP_LOCAL_ONLY: _ClassVar[SecureEnvKeyDetails.BackupStatus]
        BACKUP_STATUS_BACKED_UP_REMOTE_ONLY: _ClassVar[SecureEnvKeyDetails.BackupStatus]
        BACKUP_STATUS_BACKED_UP_LOCAL_AND_REMOTE: _ClassVar[SecureEnvKeyDetails.BackupStatus]
    BACKUP_STATUS_UNSPECIFIED: SecureEnvKeyDetails.BackupStatus
    BACKUP_STATUS_NOT_BACKED_UP: SecureEnvKeyDetails.BackupStatus
    BACKUP_STATUS_BACKED_UP_LOCAL_ONLY: SecureEnvKeyDetails.BackupStatus
    BACKUP_STATUS_BACKED_UP_REMOTE_ONLY: SecureEnvKeyDetails.BackupStatus
    BACKUP_STATUS_BACKED_UP_LOCAL_AND_REMOTE: SecureEnvKeyDetails.BackupStatus
    BACKUP_STATUS_FIELD_NUMBER: _ClassVar[int]
    backup_status: SecureEnvKeyDetails.BackupStatus
    def __init__(self, backup_status: _Optional[_Union[SecureEnvKeyDetails.BackupStatus, str]] = ...) -> None: ...

class SecureEnvErrorDetails(_message.Message):
    __slots__ = ("win_km_error_code", "dpapi_last_error_code", "win_km_error_source", "sek_status_code")
    class ErrorSource(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        UNKNOWN: _ClassVar[SecureEnvErrorDetails.ErrorSource]
        ENCRYPTION: _ClassVar[SecureEnvErrorDetails.ErrorSource]
        DECRYPTION: _ClassVar[SecureEnvErrorDetails.ErrorSource]
    UNKNOWN: SecureEnvErrorDetails.ErrorSource
    ENCRYPTION: SecureEnvErrorDetails.ErrorSource
    DECRYPTION: SecureEnvErrorDetails.ErrorSource
    WIN_KM_ERROR_CODE_FIELD_NUMBER: _ClassVar[int]
    DPAPI_LAST_ERROR_CODE_FIELD_NUMBER: _ClassVar[int]
    WIN_KM_ERROR_SOURCE_FIELD_NUMBER: _ClassVar[int]
    SEK_STATUS_CODE_FIELD_NUMBER: _ClassVar[int]
    win_km_error_code: int
    dpapi_last_error_code: int
    win_km_error_source: SecureEnvErrorDetails.ErrorSource
    sek_status_code: int
    def __init__(self, win_km_error_code: _Optional[int] = ..., dpapi_last_error_code: _Optional[int] = ..., win_km_error_source: _Optional[_Union[SecureEnvErrorDetails.ErrorSource, str]] = ..., sek_status_code: _Optional[int] = ...) -> None: ...

class GuestDisplayTimingMetrics(_message.Message):
    __slots__ = ("semaphore_wait_duration_ms", "ipc_response_duration_ms", "pcs_response_duration_ms")
    SEMAPHORE_WAIT_DURATION_MS_FIELD_NUMBER: _ClassVar[int]
    IPC_RESPONSE_DURATION_MS_FIELD_NUMBER: _ClassVar[int]
    PCS_RESPONSE_DURATION_MS_FIELD_NUMBER: _ClassVar[int]
    semaphore_wait_duration_ms: int
    ipc_response_duration_ms: int
    pcs_response_duration_ms: int
    def __init__(self, semaphore_wait_duration_ms: _Optional[int] = ..., ipc_response_duration_ms: _Optional[int] = ..., pcs_response_duration_ms: _Optional[int] = ...) -> None: ...

class EmulatorLaunchDetails(_message.Message):
    __slots__ = ("total_launch_duration", "total_duration_prelaunch_steps", "userdata_preparation_duration", "configuration_duration", "memory_policy_duration", "log_cleanup_duration_prelaunch", "total_duration_launch_steps", "kiwi_vm_connection_duration", "pcs_connection_duration", "log_cleanup_duration_launch", "launch_type", "android_boot_progress")
    class LaunchType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        LAUNCH_TYPE_UNKNOWN: _ClassVar[EmulatorLaunchDetails.LaunchType]
        LAUNCH_TYPE_SIGNED_IN: _ClassVar[EmulatorLaunchDetails.LaunchType]
        LAUNCH_TYPE_INITIAL: _ClassVar[EmulatorLaunchDetails.LaunchType]
    LAUNCH_TYPE_UNKNOWN: EmulatorLaunchDetails.LaunchType
    LAUNCH_TYPE_SIGNED_IN: EmulatorLaunchDetails.LaunchType
    LAUNCH_TYPE_INITIAL: EmulatorLaunchDetails.LaunchType
    class TimePeriod(_message.Message):
        __slots__ = ("start_ms", "length_ms")
        START_MS_FIELD_NUMBER: _ClassVar[int]
        LENGTH_MS_FIELD_NUMBER: _ClassVar[int]
        start_ms: int
        length_ms: int
        def __init__(self, start_ms: _Optional[int] = ..., length_ms: _Optional[int] = ...) -> None: ...
    TOTAL_LAUNCH_DURATION_FIELD_NUMBER: _ClassVar[int]
    TOTAL_DURATION_PRELAUNCH_STEPS_FIELD_NUMBER: _ClassVar[int]
    USERDATA_PREPARATION_DURATION_FIELD_NUMBER: _ClassVar[int]
    CONFIGURATION_DURATION_FIELD_NUMBER: _ClassVar[int]
    MEMORY_POLICY_DURATION_FIELD_NUMBER: _ClassVar[int]
    LOG_CLEANUP_DURATION_PRELAUNCH_FIELD_NUMBER: _ClassVar[int]
    TOTAL_DURATION_LAUNCH_STEPS_FIELD_NUMBER: _ClassVar[int]
    KIWI_VM_CONNECTION_DURATION_FIELD_NUMBER: _ClassVar[int]
    PCS_CONNECTION_DURATION_FIELD_NUMBER: _ClassVar[int]
    LOG_CLEANUP_DURATION_LAUNCH_FIELD_NUMBER: _ClassVar[int]
    LAUNCH_TYPE_FIELD_NUMBER: _ClassVar[int]
    ANDROID_BOOT_PROGRESS_FIELD_NUMBER: _ClassVar[int]
    total_launch_duration: EmulatorLaunchDetails.TimePeriod
    total_duration_prelaunch_steps: EmulatorLaunchDetails.TimePeriod
    userdata_preparation_duration: EmulatorLaunchDetails.TimePeriod
    configuration_duration: EmulatorLaunchDetails.TimePeriod
    memory_policy_duration: EmulatorLaunchDetails.TimePeriod
    log_cleanup_duration_prelaunch: EmulatorLaunchDetails.TimePeriod
    total_duration_launch_steps: EmulatorLaunchDetails.TimePeriod
    kiwi_vm_connection_duration: EmulatorLaunchDetails.TimePeriod
    pcs_connection_duration: EmulatorLaunchDetails.TimePeriod
    log_cleanup_duration_launch: EmulatorLaunchDetails.TimePeriod
    launch_type: EmulatorLaunchDetails.LaunchType
    android_boot_progress: int
    def __init__(self, total_launch_duration: _Optional[_Union[EmulatorLaunchDetails.TimePeriod, _Mapping]] = ..., total_duration_prelaunch_steps: _Optional[_Union[EmulatorLaunchDetails.TimePeriod, _Mapping]] = ..., userdata_preparation_duration: _Optional[_Union[EmulatorLaunchDetails.TimePeriod, _Mapping]] = ..., configuration_duration: _Optional[_Union[EmulatorLaunchDetails.TimePeriod, _Mapping]] = ..., memory_policy_duration: _Optional[_Union[EmulatorLaunchDetails.TimePeriod, _Mapping]] = ..., log_cleanup_duration_prelaunch: _Optional[_Union[EmulatorLaunchDetails.TimePeriod, _Mapping]] = ..., total_duration_launch_steps: _Optional[_Union[EmulatorLaunchDetails.TimePeriod, _Mapping]] = ..., kiwi_vm_connection_duration: _Optional[_Union[EmulatorLaunchDetails.TimePeriod, _Mapping]] = ..., pcs_connection_duration: _Optional[_Union[EmulatorLaunchDetails.TimePeriod, _Mapping]] = ..., log_cleanup_duration_launch: _Optional[_Union[EmulatorLaunchDetails.TimePeriod, _Mapping]] = ..., launch_type: _Optional[_Union[EmulatorLaunchDetails.LaunchType, str]] = ..., android_boot_progress: _Optional[int] = ...) -> None: ...

class AndroidBootDetails(_message.Message):
    __slots__ = ("boot_stage", "start_ms")
    class BootStage(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        BOOT_STAGE_UNKNOWN: _ClassVar[AndroidBootDetails.BootStage]
        BOOT_STAGE_INIT_FIRST_STAGE: _ClassVar[AndroidBootDetails.BootStage]
        BOOT_STAGE_INIT_SECOND_STAGE: _ClassVar[AndroidBootDetails.BootStage]
        BOOT_STAGE_LOGD_STARTED: _ClassVar[AndroidBootDetails.BootStage]
        BOOT_STAGE_VOLD_STARTED: _ClassVar[AndroidBootDetails.BootStage]
        BOOT_STAGE_SYSTEM_BEGIN: _ClassVar[AndroidBootDetails.BootStage]
        BOOT_STAGE_KEYMASTER_READY: _ClassVar[AndroidBootDetails.BootStage]
        BOOT_STAGE_TOMBSTONED_STARTED: _ClassVar[AndroidBootDetails.BootStage]
        BOOT_STAGE_SURFACEFLINGER_STARTED: _ClassVar[AndroidBootDetails.BootStage]
        BOOT_STAGE_PERFETTO_TRACE_ON_BOOT_STARTED: _ClassVar[AndroidBootDetails.BootStage]
        BOOT_STAGE_STORAGED_STARTED: _ClassVar[AndroidBootDetails.BootStage]
        BOOT_STAGE_MDNSD_STARTED: _ClassVar[AndroidBootDetails.BootStage]
        BOOT_STAGE_PERFETTO_FTRACE_ENABLED: _ClassVar[AndroidBootDetails.BootStage]
        BOOT_STAGE_MEDIASWCODEC_STARTING: _ClassVar[AndroidBootDetails.BootStage]
        BOOT_STAGE_BOOTANIM_STARTED: _ClassVar[AndroidBootDetails.BootStage]
        BOOT_STAGE_SYSTEMSERVER_ENTERED: _ClassVar[AndroidBootDetails.BootStage]
        BOOT_STAGE_DISPLAY_MANAGER_SERVICE_STARTING: _ClassVar[AndroidBootDetails.BootStage]
        BOOT_STAGE_TRUST_MANAGER_SERVICE_STARTING: _ClassVar[AndroidBootDetails.BootStage]
        BOOT_STAGE_PCS_CONTROL_SERVICE_SET: _ClassVar[AndroidBootDetails.BootStage]
    BOOT_STAGE_UNKNOWN: AndroidBootDetails.BootStage
    BOOT_STAGE_INIT_FIRST_STAGE: AndroidBootDetails.BootStage
    BOOT_STAGE_INIT_SECOND_STAGE: AndroidBootDetails.BootStage
    BOOT_STAGE_LOGD_STARTED: AndroidBootDetails.BootStage
    BOOT_STAGE_VOLD_STARTED: AndroidBootDetails.BootStage
    BOOT_STAGE_SYSTEM_BEGIN: AndroidBootDetails.BootStage
    BOOT_STAGE_KEYMASTER_READY: AndroidBootDetails.BootStage
    BOOT_STAGE_TOMBSTONED_STARTED: AndroidBootDetails.BootStage
    BOOT_STAGE_SURFACEFLINGER_STARTED: AndroidBootDetails.BootStage
    BOOT_STAGE_PERFETTO_TRACE_ON_BOOT_STARTED: AndroidBootDetails.BootStage
    BOOT_STAGE_STORAGED_STARTED: AndroidBootDetails.BootStage
    BOOT_STAGE_MDNSD_STARTED: AndroidBootDetails.BootStage
    BOOT_STAGE_PERFETTO_FTRACE_ENABLED: AndroidBootDetails.BootStage
    BOOT_STAGE_MEDIASWCODEC_STARTING: AndroidBootDetails.BootStage
    BOOT_STAGE_BOOTANIM_STARTED: AndroidBootDetails.BootStage
    BOOT_STAGE_SYSTEMSERVER_ENTERED: AndroidBootDetails.BootStage
    BOOT_STAGE_DISPLAY_MANAGER_SERVICE_STARTING: AndroidBootDetails.BootStage
    BOOT_STAGE_TRUST_MANAGER_SERVICE_STARTING: AndroidBootDetails.BootStage
    BOOT_STAGE_PCS_CONTROL_SERVICE_SET: AndroidBootDetails.BootStage
    BOOT_STAGE_FIELD_NUMBER: _ClassVar[int]
    START_MS_FIELD_NUMBER: _ClassVar[int]
    boot_stage: AndroidBootDetails.BootStage
    start_ms: int
    def __init__(self, boot_stage: _Optional[_Union[AndroidBootDetails.BootStage, str]] = ..., start_ms: _Optional[int] = ...) -> None: ...

class HistogramBucket(_message.Message):
    __slots__ = ("range_start", "range_end", "count")
    RANGE_START_FIELD_NUMBER: _ClassVar[int]
    RANGE_END_FIELD_NUMBER: _ClassVar[int]
    COUNT_FIELD_NUMBER: _ClassVar[int]
    range_start: int
    range_end: int
    count: int
    def __init__(self, range_start: _Optional[int] = ..., range_end: _Optional[int] = ..., count: _Optional[int] = ...) -> None: ...

class PackageDetails(_message.Message):
    __slots__ = ("package_name", "version_string", "version_code", "architecture", "platform", "source_type", "custom_installer_package_name")
    class SourceType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        SOURCE_TYPE_UNKNOWN: _ClassVar[PackageDetails.SourceType]
        SOURCE_TYPE_ADB: _ClassVar[PackageDetails.SourceType]
        SOURCE_TYPE_PLAY_STORE: _ClassVar[PackageDetails.SourceType]
        SOURCE_TYPE_CUSTOM: _ClassVar[PackageDetails.SourceType]
        SOURCE_TYPE_PACKAGE_INSTALLER: _ClassVar[PackageDetails.SourceType]
        SOURCE_TYPE_SYSTEM_APP: _ClassVar[PackageDetails.SourceType]
    SOURCE_TYPE_UNKNOWN: PackageDetails.SourceType
    SOURCE_TYPE_ADB: PackageDetails.SourceType
    SOURCE_TYPE_PLAY_STORE: PackageDetails.SourceType
    SOURCE_TYPE_CUSTOM: PackageDetails.SourceType
    SOURCE_TYPE_PACKAGE_INSTALLER: PackageDetails.SourceType
    SOURCE_TYPE_SYSTEM_APP: PackageDetails.SourceType
    PACKAGE_NAME_FIELD_NUMBER: _ClassVar[int]
    VERSION_STRING_FIELD_NUMBER: _ClassVar[int]
    VERSION_CODE_FIELD_NUMBER: _ClassVar[int]
    ARCHITECTURE_FIELD_NUMBER: _ClassVar[int]
    PLATFORM_FIELD_NUMBER: _ClassVar[int]
    SOURCE_TYPE_FIELD_NUMBER: _ClassVar[int]
    CUSTOM_INSTALLER_PACKAGE_NAME_FIELD_NUMBER: _ClassVar[int]
    package_name: str
    version_string: str
    version_code: int
    architecture: AndroidAbi
    platform: GamePlatform
    source_type: PackageDetails.SourceType
    custom_installer_package_name: str
    def __init__(self, package_name: _Optional[str] = ..., version_string: _Optional[str] = ..., version_code: _Optional[int] = ..., architecture: _Optional[_Union[AndroidAbi, str]] = ..., platform: _Optional[_Union[GamePlatform, str]] = ..., source_type: _Optional[_Union[PackageDetails.SourceType, str]] = ..., custom_installer_package_name: _Optional[str] = ...) -> None: ...

class CrashDetails(_message.Message):
    __slots__ = ("crash_timestamp_usec", "crash_package_name", "is_platform_crash", "crash_source")
    class CrashSource(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        CRASH_SOURCE_UNKNOWN: _ClassVar[CrashDetails.CrashSource]
        CRASH_SOURCE_PCS: _ClassVar[CrashDetails.CrashSource]
        CRASH_SOURCE_KIWI_TOMBSTONED: _ClassVar[CrashDetails.CrashSource]
    CRASH_SOURCE_UNKNOWN: CrashDetails.CrashSource
    CRASH_SOURCE_PCS: CrashDetails.CrashSource
    CRASH_SOURCE_KIWI_TOMBSTONED: CrashDetails.CrashSource
    CRASH_TIMESTAMP_USEC_FIELD_NUMBER: _ClassVar[int]
    CRASH_PACKAGE_NAME_FIELD_NUMBER: _ClassVar[int]
    IS_PLATFORM_CRASH_FIELD_NUMBER: _ClassVar[int]
    CRASH_SOURCE_FIELD_NUMBER: _ClassVar[int]
    crash_timestamp_usec: int
    crash_package_name: str
    is_platform_crash: bool
    crash_source: CrashDetails.CrashSource
    def __init__(self, crash_timestamp_usec: _Optional[int] = ..., crash_package_name: _Optional[str] = ..., is_platform_crash: _Optional[bool] = ..., crash_source: _Optional[_Union[CrashDetails.CrashSource, str]] = ...) -> None: ...

class HwDetails(_message.Message):
    __slots__ = ("cpus", "gpus", "disks", "mems", "motherboard", "audio_devices", "system", "custom_page_files")
    class BiosType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        BIOS_TYPE_UNKNOWN: _ClassVar[HwDetails.BiosType]
        BIOS_TYPE_LEGACY: _ClassVar[HwDetails.BiosType]
        BIOS_TYPE_UEFI: _ClassVar[HwDetails.BiosType]
    BIOS_TYPE_UNKNOWN: HwDetails.BiosType
    BIOS_TYPE_LEGACY: HwDetails.BiosType
    BIOS_TYPE_UEFI: HwDetails.BiosType
    class Cpu(_message.Message):
        __slots__ = ("num_cores", "num_logical_processors", "cpu_manufacturer", "cpu_version")
        NUM_CORES_FIELD_NUMBER: _ClassVar[int]
        NUM_LOGICAL_PROCESSORS_FIELD_NUMBER: _ClassVar[int]
        CPU_MANUFACTURER_FIELD_NUMBER: _ClassVar[int]
        CPU_VERSION_FIELD_NUMBER: _ClassVar[int]
        num_cores: int
        num_logical_processors: int
        cpu_manufacturer: str
        cpu_version: str
        def __init__(self, num_cores: _Optional[int] = ..., num_logical_processors: _Optional[int] = ..., cpu_manufacturer: _Optional[str] = ..., cpu_version: _Optional[str] = ...) -> None: ...
    class Gpu(_message.Message):
        __slots__ = ("gpu_name", "gpu_adapter_ram_bytes", "gpu_driver_version", "gpu_adapter_vram_bytes", "supports_vulkan", "gpu_tier", "primary_driver_currentness", "secondary_driver_currentness", "default_driver_currentness", "gpu_manufacturer")
        GPU_NAME_FIELD_NUMBER: _ClassVar[int]
        GPU_ADAPTER_RAM_BYTES_FIELD_NUMBER: _ClassVar[int]
        GPU_DRIVER_VERSION_FIELD_NUMBER: _ClassVar[int]
        GPU_ADAPTER_VRAM_BYTES_FIELD_NUMBER: _ClassVar[int]
        SUPPORTS_VULKAN_FIELD_NUMBER: _ClassVar[int]
        GPU_TIER_FIELD_NUMBER: _ClassVar[int]
        PRIMARY_DRIVER_CURRENTNESS_FIELD_NUMBER: _ClassVar[int]
        SECONDARY_DRIVER_CURRENTNESS_FIELD_NUMBER: _ClassVar[int]
        DEFAULT_DRIVER_CURRENTNESS_FIELD_NUMBER: _ClassVar[int]
        GPU_MANUFACTURER_FIELD_NUMBER: _ClassVar[int]
        gpu_name: str
        gpu_adapter_ram_bytes: int
        gpu_driver_version: str
        gpu_adapter_vram_bytes: int
        supports_vulkan: bool
        gpu_tier: MachineTier
        primary_driver_currentness: GraphicsDriverCurrentness
        secondary_driver_currentness: GraphicsDriverCurrentness
        default_driver_currentness: GraphicsDriverCurrentness
        gpu_manufacturer: str
        def __init__(self, gpu_name: _Optional[str] = ..., gpu_adapter_ram_bytes: _Optional[int] = ..., gpu_driver_version: _Optional[str] = ..., gpu_adapter_vram_bytes: _Optional[int] = ..., supports_vulkan: _Optional[bool] = ..., gpu_tier: _Optional[_Union[MachineTier, str]] = ..., primary_driver_currentness: _Optional[_Union[GraphicsDriverCurrentness, str]] = ..., secondary_driver_currentness: _Optional[_Union[GraphicsDriverCurrentness, str]] = ..., default_driver_currentness: _Optional[_Union[GraphicsDriverCurrentness, str]] = ..., gpu_manufacturer: _Optional[str] = ...) -> None: ...
    class Disk(_message.Message):
        __slots__ = ("model", "interface_type", "disk_size_bytes", "media_type")
        MODEL_FIELD_NUMBER: _ClassVar[int]
        INTERFACE_TYPE_FIELD_NUMBER: _ClassVar[int]
        DISK_SIZE_BYTES_FIELD_NUMBER: _ClassVar[int]
        MEDIA_TYPE_FIELD_NUMBER: _ClassVar[int]
        model: str
        interface_type: DiskInterfaceType
        disk_size_bytes: int
        media_type: DiskMediaType
        def __init__(self, model: _Optional[str] = ..., interface_type: _Optional[_Union[DiskInterfaceType, str]] = ..., disk_size_bytes: _Optional[int] = ..., media_type: _Optional[_Union[DiskMediaType, str]] = ...) -> None: ...
    class Memory(_message.Message):
        __slots__ = ("memory_size_bytes", "clock_speed", "part_num")
        MEMORY_SIZE_BYTES_FIELD_NUMBER: _ClassVar[int]
        CLOCK_SPEED_FIELD_NUMBER: _ClassVar[int]
        PART_NUM_FIELD_NUMBER: _ClassVar[int]
        memory_size_bytes: int
        clock_speed: int
        part_num: str
        def __init__(self, memory_size_bytes: _Optional[int] = ..., clock_speed: _Optional[int] = ..., part_num: _Optional[str] = ...) -> None: ...
    class AudioDevice(_message.Message):
        __slots__ = ("device_name", "manufacturer", "audio_device_status", "audio_device_status_info", "config_manager_error_code", "driver_name", "driver_version", "driver_provider_name")
        DEVICE_NAME_FIELD_NUMBER: _ClassVar[int]
        MANUFACTURER_FIELD_NUMBER: _ClassVar[int]
        AUDIO_DEVICE_STATUS_FIELD_NUMBER: _ClassVar[int]
        AUDIO_DEVICE_STATUS_INFO_FIELD_NUMBER: _ClassVar[int]
        CONFIG_MANAGER_ERROR_CODE_FIELD_NUMBER: _ClassVar[int]
        DRIVER_NAME_FIELD_NUMBER: _ClassVar[int]
        DRIVER_VERSION_FIELD_NUMBER: _ClassVar[int]
        DRIVER_PROVIDER_NAME_FIELD_NUMBER: _ClassVar[int]
        device_name: str
        manufacturer: str
        audio_device_status: str
        audio_device_status_info: int
        config_manager_error_code: int
        driver_name: str
        driver_version: str
        driver_provider_name: str
        def __init__(self, device_name: _Optional[str] = ..., manufacturer: _Optional[str] = ..., audio_device_status: _Optional[str] = ..., audio_device_status_info: _Optional[int] = ..., config_manager_error_code: _Optional[int] = ..., driver_name: _Optional[str] = ..., driver_version: _Optional[str] = ..., driver_provider_name: _Optional[str] = ...) -> None: ...
    class Motherboard(_message.Message):
        __slots__ = ("manufacturer", "product")
        MANUFACTURER_FIELD_NUMBER: _ClassVar[int]
        PRODUCT_FIELD_NUMBER: _ClassVar[int]
        manufacturer: str
        product: str
        def __init__(self, manufacturer: _Optional[str] = ..., product: _Optional[str] = ...) -> None: ...
    class System(_message.Message):
        __slots__ = ("manufacturer", "model", "bios_version", "bios_manufacturer", "automatic_managed_page_file", "bios_type")
        MANUFACTURER_FIELD_NUMBER: _ClassVar[int]
        MODEL_FIELD_NUMBER: _ClassVar[int]
        BIOS_VERSION_FIELD_NUMBER: _ClassVar[int]
        BIOS_MANUFACTURER_FIELD_NUMBER: _ClassVar[int]
        AUTOMATIC_MANAGED_PAGE_FILE_FIELD_NUMBER: _ClassVar[int]
        BIOS_TYPE_FIELD_NUMBER: _ClassVar[int]
        manufacturer: str
        model: str
        bios_version: _containers.RepeatedScalarFieldContainer[str]
        bios_manufacturer: str
        automatic_managed_page_file: bool
        bios_type: HwDetails.BiosType
        def __init__(self, manufacturer: _Optional[str] = ..., model: _Optional[str] = ..., bios_version: _Optional[_Iterable[str]] = ..., bios_manufacturer: _Optional[str] = ..., automatic_managed_page_file: _Optional[bool] = ..., bios_type: _Optional[_Union[HwDetails.BiosType, str]] = ...) -> None: ...
    class CustomPageFile(_message.Message):
        __slots__ = ("is_system_managed", "initial_size_bytes", "max_size_bytes")
        IS_SYSTEM_MANAGED_FIELD_NUMBER: _ClassVar[int]
        INITIAL_SIZE_BYTES_FIELD_NUMBER: _ClassVar[int]
        MAX_SIZE_BYTES_FIELD_NUMBER: _ClassVar[int]
        is_system_managed: bool
        initial_size_bytes: int
        max_size_bytes: int
        def __init__(self, is_system_managed: _Optional[bool] = ..., initial_size_bytes: _Optional[int] = ..., max_size_bytes: _Optional[int] = ...) -> None: ...
    CPUS_FIELD_NUMBER: _ClassVar[int]
    GPUS_FIELD_NUMBER: _ClassVar[int]
    DISKS_FIELD_NUMBER: _ClassVar[int]
    MEMS_FIELD_NUMBER: _ClassVar[int]
    MOTHERBOARD_FIELD_NUMBER: _ClassVar[int]
    AUDIO_DEVICES_FIELD_NUMBER: _ClassVar[int]
    SYSTEM_FIELD_NUMBER: _ClassVar[int]
    CUSTOM_PAGE_FILES_FIELD_NUMBER: _ClassVar[int]
    cpus: _containers.RepeatedCompositeFieldContainer[HwDetails.Cpu]
    gpus: _containers.RepeatedCompositeFieldContainer[HwDetails.Gpu]
    disks: _containers.RepeatedCompositeFieldContainer[HwDetails.Disk]
    mems: _containers.RepeatedCompositeFieldContainer[HwDetails.Memory]
    motherboard: HwDetails.Motherboard
    audio_devices: _containers.RepeatedCompositeFieldContainer[HwDetails.AudioDevice]
    system: HwDetails.System
    custom_page_files: _containers.RepeatedCompositeFieldContainer[HwDetails.CustomPageFile]
    def __init__(self, cpus: _Optional[_Iterable[_Union[HwDetails.Cpu, _Mapping]]] = ..., gpus: _Optional[_Iterable[_Union[HwDetails.Gpu, _Mapping]]] = ..., disks: _Optional[_Iterable[_Union[HwDetails.Disk, _Mapping]]] = ..., mems: _Optional[_Iterable[_Union[HwDetails.Memory, _Mapping]]] = ..., motherboard: _Optional[_Union[HwDetails.Motherboard, _Mapping]] = ..., audio_devices: _Optional[_Iterable[_Union[HwDetails.AudioDevice, _Mapping]]] = ..., system: _Optional[_Union[HwDetails.System, _Mapping]] = ..., custom_page_files: _Optional[_Iterable[_Union[HwDetails.CustomPageFile, _Mapping]]] = ...) -> None: ...

class PhenotypeDetails(_message.Message):
    __slots__ = ("flags_checkout_details", "heterodyne_fetch_details")
    class FlagsCheckoutDetails(_message.Message):
        __slots__ = ("latest_on_disk_snapshot", "committed_snapshot", "latest_flags_differ", "latest_experiment_token_differs", "use_site", "use_site_count", "phenotype_module_start_timestamp_sec", "immediate_sync_available")
        class SnapshotDetails(_message.Message):
            __slots__ = ("server_timestamp_sec", "client_sync_timestamp_sec", "is_default", "is_zwieback", "synced_this_instance")
            SERVER_TIMESTAMP_SEC_FIELD_NUMBER: _ClassVar[int]
            CLIENT_SYNC_TIMESTAMP_SEC_FIELD_NUMBER: _ClassVar[int]
            IS_DEFAULT_FIELD_NUMBER: _ClassVar[int]
            IS_ZWIEBACK_FIELD_NUMBER: _ClassVar[int]
            SYNCED_THIS_INSTANCE_FIELD_NUMBER: _ClassVar[int]
            server_timestamp_sec: int
            client_sync_timestamp_sec: int
            is_default: bool
            is_zwieback: bool
            synced_this_instance: bool
            def __init__(self, server_timestamp_sec: _Optional[int] = ..., client_sync_timestamp_sec: _Optional[int] = ..., is_default: _Optional[bool] = ..., is_zwieback: _Optional[bool] = ..., synced_this_instance: _Optional[bool] = ...) -> None: ...
        LATEST_ON_DISK_SNAPSHOT_FIELD_NUMBER: _ClassVar[int]
        COMMITTED_SNAPSHOT_FIELD_NUMBER: _ClassVar[int]
        LATEST_FLAGS_DIFFER_FIELD_NUMBER: _ClassVar[int]
        LATEST_EXPERIMENT_TOKEN_DIFFERS_FIELD_NUMBER: _ClassVar[int]
        USE_SITE_FIELD_NUMBER: _ClassVar[int]
        USE_SITE_COUNT_FIELD_NUMBER: _ClassVar[int]
        PHENOTYPE_MODULE_START_TIMESTAMP_SEC_FIELD_NUMBER: _ClassVar[int]
        IMMEDIATE_SYNC_AVAILABLE_FIELD_NUMBER: _ClassVar[int]
        latest_on_disk_snapshot: PhenotypeDetails.FlagsCheckoutDetails.SnapshotDetails
        committed_snapshot: PhenotypeDetails.FlagsCheckoutDetails.SnapshotDetails
        latest_flags_differ: bool
        latest_experiment_token_differs: bool
        use_site: int
        use_site_count: int
        phenotype_module_start_timestamp_sec: int
        immediate_sync_available: bool
        def __init__(self, latest_on_disk_snapshot: _Optional[_Union[PhenotypeDetails.FlagsCheckoutDetails.SnapshotDetails, _Mapping]] = ..., committed_snapshot: _Optional[_Union[PhenotypeDetails.FlagsCheckoutDetails.SnapshotDetails, _Mapping]] = ..., latest_flags_differ: _Optional[bool] = ..., latest_experiment_token_differs: _Optional[bool] = ..., use_site: _Optional[int] = ..., use_site_count: _Optional[int] = ..., phenotype_module_start_timestamp_sec: _Optional[int] = ..., immediate_sync_available: _Optional[bool] = ...) -> None: ...
    class HeterodyneFetchDetails(_message.Message):
        __slots__ = ("response_code", "is_zwieback", "elapsed_time_ms")
        RESPONSE_CODE_FIELD_NUMBER: _ClassVar[int]
        IS_ZWIEBACK_FIELD_NUMBER: _ClassVar[int]
        ELAPSED_TIME_MS_FIELD_NUMBER: _ClassVar[int]
        response_code: int
        is_zwieback: bool
        elapsed_time_ms: int
        def __init__(self, response_code: _Optional[int] = ..., is_zwieback: _Optional[bool] = ..., elapsed_time_ms: _Optional[int] = ...) -> None: ...
    FLAGS_CHECKOUT_DETAILS_FIELD_NUMBER: _ClassVar[int]
    HETERODYNE_FETCH_DETAILS_FIELD_NUMBER: _ClassVar[int]
    flags_checkout_details: PhenotypeDetails.FlagsCheckoutDetails
    heterodyne_fetch_details: PhenotypeDetails.HeterodyneFetchDetails
    def __init__(self, flags_checkout_details: _Optional[_Union[PhenotypeDetails.FlagsCheckoutDetails, _Mapping]] = ..., heterodyne_fetch_details: _Optional[_Union[PhenotypeDetails.HeterodyneFetchDetails, _Mapping]] = ...) -> None: ...

class AppInstallDetails(_message.Message):
    __slots__ = ("attempt_id", "app_type", "pending_download_count", "game_library_size", "attempt_free_purchase", "acquisition_state", "is_game_install_referrer_present", "app_library_version", "dynasty_game_installation_flow", "is_purchased_through_battlestar")
    class AppType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        APP_TYPE_UNKNOWN: _ClassVar[AppInstallDetails.AppType]
        APP_TYPE_ANDROID: _ClassVar[AppInstallDetails.AppType]
        APP_TYPE_PC: _ClassVar[AppInstallDetails.AppType]
    APP_TYPE_UNKNOWN: AppInstallDetails.AppType
    APP_TYPE_ANDROID: AppInstallDetails.AppType
    APP_TYPE_PC: AppInstallDetails.AppType
    class AcquisitionState(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        ACQUISITION_STATE_UNSPECIFIED: _ClassVar[AppInstallDetails.AcquisitionState]
        ALREADY_ACQUIRED: _ClassVar[AppInstallDetails.AcquisitionState]
        JUST_ACQUIRED: _ClassVar[AppInstallDetails.AcquisitionState]
        ACQUIRE_WITH_PHONESKY: _ClassVar[AppInstallDetails.AcquisitionState]
    ACQUISITION_STATE_UNSPECIFIED: AppInstallDetails.AcquisitionState
    ALREADY_ACQUIRED: AppInstallDetails.AcquisitionState
    JUST_ACQUIRED: AppInstallDetails.AcquisitionState
    ACQUIRE_WITH_PHONESKY: AppInstallDetails.AcquisitionState
    ATTEMPT_ID_FIELD_NUMBER: _ClassVar[int]
    APP_TYPE_FIELD_NUMBER: _ClassVar[int]
    PENDING_DOWNLOAD_COUNT_FIELD_NUMBER: _ClassVar[int]
    GAME_LIBRARY_SIZE_FIELD_NUMBER: _ClassVar[int]
    ATTEMPT_FREE_PURCHASE_FIELD_NUMBER: _ClassVar[int]
    ACQUISITION_STATE_FIELD_NUMBER: _ClassVar[int]
    IS_GAME_INSTALL_REFERRER_PRESENT_FIELD_NUMBER: _ClassVar[int]
    APP_LIBRARY_VERSION_FIELD_NUMBER: _ClassVar[int]
    DYNASTY_GAME_INSTALLATION_FLOW_FIELD_NUMBER: _ClassVar[int]
    IS_PURCHASED_THROUGH_BATTLESTAR_FIELD_NUMBER: _ClassVar[int]
    attempt_id: str
    app_type: AppInstallDetails.AppType
    pending_download_count: int
    game_library_size: int
    attempt_free_purchase: bool
    acquisition_state: AppInstallDetails.AcquisitionState
    is_game_install_referrer_present: bool
    app_library_version: int
    dynasty_game_installation_flow: DynastyGameInstallationFlow
    is_purchased_through_battlestar: bool
    def __init__(self, attempt_id: _Optional[str] = ..., app_type: _Optional[_Union[AppInstallDetails.AppType, str]] = ..., pending_download_count: _Optional[int] = ..., game_library_size: _Optional[int] = ..., attempt_free_purchase: _Optional[bool] = ..., acquisition_state: _Optional[_Union[AppInstallDetails.AcquisitionState, str]] = ..., is_game_install_referrer_present: _Optional[bool] = ..., app_library_version: _Optional[int] = ..., dynasty_game_installation_flow: _Optional[_Union[DynastyGameInstallationFlow, str]] = ..., is_purchased_through_battlestar: _Optional[bool] = ...) -> None: ...

class SystemCompatibilityDetails(_message.Message):
    __slots__ = ("compatibility_check_id", "virtualization_enabled", "free_space_mb", "machine_tier", "hypervisor_risk_level", "hypervisor_risk_reasons", "min_requirement_failure_reasons")
    COMPATIBILITY_CHECK_ID_FIELD_NUMBER: _ClassVar[int]
    VIRTUALIZATION_ENABLED_FIELD_NUMBER: _ClassVar[int]
    FREE_SPACE_MB_FIELD_NUMBER: _ClassVar[int]
    MACHINE_TIER_FIELD_NUMBER: _ClassVar[int]
    HYPERVISOR_RISK_LEVEL_FIELD_NUMBER: _ClassVar[int]
    HYPERVISOR_RISK_REASONS_FIELD_NUMBER: _ClassVar[int]
    MIN_REQUIREMENT_FAILURE_REASONS_FIELD_NUMBER: _ClassVar[int]
    compatibility_check_id: str
    virtualization_enabled: bool
    free_space_mb: int
    machine_tier: MachineTier
    hypervisor_risk_level: HypervisorRiskLevel
    hypervisor_risk_reasons: _containers.RepeatedScalarFieldContainer[HypervisorRiskReason]
    min_requirement_failure_reasons: _containers.RepeatedScalarFieldContainer[CompatibilityMinRequirement]
    def __init__(self, compatibility_check_id: _Optional[str] = ..., virtualization_enabled: _Optional[bool] = ..., free_space_mb: _Optional[int] = ..., machine_tier: _Optional[_Union[MachineTier, str]] = ..., hypervisor_risk_level: _Optional[_Union[HypervisorRiskLevel, str]] = ..., hypervisor_risk_reasons: _Optional[_Iterable[_Union[HypervisorRiskReason, str]]] = ..., min_requirement_failure_reasons: _Optional[_Iterable[_Union[CompatibilityMinRequirement, str]]] = ...) -> None: ...

class EmulatorStateDetails(_message.Message):
    __slots__ = ("emulator_state",)
    class EmulatorState(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        EMULATOR_STATE_UNKNOWN: _ClassVar[EmulatorStateDetails.EmulatorState]
        EMULATOR_STATE_STARTING: _ClassVar[EmulatorStateDetails.EmulatorState]
        EMULATOR_STATE_STARTUP_UNHEALTHY: _ClassVar[EmulatorStateDetails.EmulatorState]
        EMULATOR_STATE_STARTUP_FAILURE: _ClassVar[EmulatorStateDetails.EmulatorState]
        EMULATOR_STATE_RUNNING_HEALTHY: _ClassVar[EmulatorStateDetails.EmulatorState]
        EMULATOR_STATE_RUNNING_UNHEALTHY: _ClassVar[EmulatorStateDetails.EmulatorState]
        EMULATOR_STATE_STOPPING: _ClassVar[EmulatorStateDetails.EmulatorState]
        EMULATOR_STATE_STOPPING_UNHEALTHY: _ClassVar[EmulatorStateDetails.EmulatorState]
        EMULATOR_STATE_NOT_RUNNING: _ClassVar[EmulatorStateDetails.EmulatorState]
    EMULATOR_STATE_UNKNOWN: EmulatorStateDetails.EmulatorState
    EMULATOR_STATE_STARTING: EmulatorStateDetails.EmulatorState
    EMULATOR_STATE_STARTUP_UNHEALTHY: EmulatorStateDetails.EmulatorState
    EMULATOR_STATE_STARTUP_FAILURE: EmulatorStateDetails.EmulatorState
    EMULATOR_STATE_RUNNING_HEALTHY: EmulatorStateDetails.EmulatorState
    EMULATOR_STATE_RUNNING_UNHEALTHY: EmulatorStateDetails.EmulatorState
    EMULATOR_STATE_STOPPING: EmulatorStateDetails.EmulatorState
    EMULATOR_STATE_STOPPING_UNHEALTHY: EmulatorStateDetails.EmulatorState
    EMULATOR_STATE_NOT_RUNNING: EmulatorStateDetails.EmulatorState
    EMULATOR_STATE_FIELD_NUMBER: _ClassVar[int]
    emulator_state: EmulatorStateDetails.EmulatorState
    def __init__(self, emulator_state: _Optional[_Union[EmulatorStateDetails.EmulatorState, str]] = ...) -> None: ...

class EmulatorExitDetails(_message.Message):
    __slots__ = ("has_pcs_connected", "has_gfxstream_initialized", "shutting_down", "emulator_uptime_ms", "pcs_foreground_package_name", "stopping_reason", "health_status", "misc_img_contents", "exit_code", "exit_method", "lifecycle_stage", "guest_kernel_panic_detected")
    HAS_PCS_CONNECTED_FIELD_NUMBER: _ClassVar[int]
    HAS_GFXSTREAM_INITIALIZED_FIELD_NUMBER: _ClassVar[int]
    SHUTTING_DOWN_FIELD_NUMBER: _ClassVar[int]
    EMULATOR_UPTIME_MS_FIELD_NUMBER: _ClassVar[int]
    PCS_FOREGROUND_PACKAGE_NAME_FIELD_NUMBER: _ClassVar[int]
    STOPPING_REASON_FIELD_NUMBER: _ClassVar[int]
    HEALTH_STATUS_FIELD_NUMBER: _ClassVar[int]
    MISC_IMG_CONTENTS_FIELD_NUMBER: _ClassVar[int]
    EXIT_CODE_FIELD_NUMBER: _ClassVar[int]
    EXIT_METHOD_FIELD_NUMBER: _ClassVar[int]
    LIFECYCLE_STAGE_FIELD_NUMBER: _ClassVar[int]
    GUEST_KERNEL_PANIC_DETECTED_FIELD_NUMBER: _ClassVar[int]
    has_pcs_connected: bool
    has_gfxstream_initialized: bool
    shutting_down: bool
    emulator_uptime_ms: int
    pcs_foreground_package_name: str
    stopping_reason: int
    health_status: int
    misc_img_contents: str
    exit_code: int
    exit_method: EmulatorExitMethod
    lifecycle_stage: int
    guest_kernel_panic_detected: bool
    def __init__(self, has_pcs_connected: _Optional[bool] = ..., has_gfxstream_initialized: _Optional[bool] = ..., shutting_down: _Optional[bool] = ..., emulator_uptime_ms: _Optional[int] = ..., pcs_foreground_package_name: _Optional[str] = ..., stopping_reason: _Optional[int] = ..., health_status: _Optional[int] = ..., misc_img_contents: _Optional[str] = ..., exit_code: _Optional[int] = ..., exit_method: _Optional[_Union[EmulatorExitMethod, str]] = ..., lifecycle_stage: _Optional[int] = ..., guest_kernel_panic_detected: _Optional[bool] = ...) -> None: ...

class EmulatorChildProcessDetails(_message.Message):
    __slots__ = ("process_type", "process_tag", "process_index")
    PROCESS_TYPE_FIELD_NUMBER: _ClassVar[int]
    PROCESS_TAG_FIELD_NUMBER: _ClassVar[int]
    PROCESS_INDEX_FIELD_NUMBER: _ClassVar[int]
    process_type: EmulatorProcessType
    process_tag: str
    process_index: int
    def __init__(self, process_type: _Optional[_Union[EmulatorProcessType, str]] = ..., process_tag: _Optional[str] = ..., process_index: _Optional[int] = ...) -> None: ...

class EmulatorChildProcessExitDetails(_message.Message):
    __slots__ = ("exit_code", "process_type")
    EXIT_CODE_FIELD_NUMBER: _ClassVar[int]
    PROCESS_TYPE_FIELD_NUMBER: _ClassVar[int]
    exit_code: int
    process_type: EmulatorProcessType
    def __init__(self, exit_code: _Optional[int] = ..., process_type: _Optional[_Union[EmulatorProcessType, str]] = ...) -> None: ...

class WaveFormatDetails(_message.Message):
    __slots__ = ("requested", "modified", "closest_matched")
    REQUESTED_FIELD_NUMBER: _ClassVar[int]
    MODIFIED_FIELD_NUMBER: _ClassVar[int]
    CLOSEST_MATCHED_FIELD_NUMBER: _ClassVar[int]
    requested: WaveFormat
    modified: WaveFormat
    closest_matched: WaveFormat
    def __init__(self, requested: _Optional[_Union[WaveFormat, _Mapping]] = ..., modified: _Optional[_Union[WaveFormat, _Mapping]] = ..., closest_matched: _Optional[_Union[WaveFormat, _Mapping]] = ...) -> None: ...

class WaveFormat(_message.Message):
    __slots__ = ("format_tag", "channels", "samples_per_sec", "avg_bytes_per_sec", "block_align", "bits_per_sample", "size_bytes", "samples", "channel_mask", "sub_format")
    class WaveFormatSubFormat(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        KSDATAFORMAT_SUBTYPE_INVALID: _ClassVar[WaveFormat.WaveFormatSubFormat]
        KSDATAFORMAT_SUBTYPE_ANALOG: _ClassVar[WaveFormat.WaveFormatSubFormat]
        KSDATAFORMAT_SUBTYPE_PCM: _ClassVar[WaveFormat.WaveFormatSubFormat]
        KSDATAFORMAT_SUBTYPE_IEEE_FLOAT: _ClassVar[WaveFormat.WaveFormatSubFormat]
        KSDATAFORMAT_SUBTYPE_DRM: _ClassVar[WaveFormat.WaveFormatSubFormat]
        KSDATAFORMAT_SUBTYPE_ALAW: _ClassVar[WaveFormat.WaveFormatSubFormat]
        KSDATAFORMAT_SUBTYPE_MULAW: _ClassVar[WaveFormat.WaveFormatSubFormat]
        KSDATAFORMAT_SUBTYPE_ADPCM: _ClassVar[WaveFormat.WaveFormatSubFormat]
        KSDATAFORMAT_SUBTYPE_MPEG: _ClassVar[WaveFormat.WaveFormatSubFormat]
    KSDATAFORMAT_SUBTYPE_INVALID: WaveFormat.WaveFormatSubFormat
    KSDATAFORMAT_SUBTYPE_ANALOG: WaveFormat.WaveFormatSubFormat
    KSDATAFORMAT_SUBTYPE_PCM: WaveFormat.WaveFormatSubFormat
    KSDATAFORMAT_SUBTYPE_IEEE_FLOAT: WaveFormat.WaveFormatSubFormat
    KSDATAFORMAT_SUBTYPE_DRM: WaveFormat.WaveFormatSubFormat
    KSDATAFORMAT_SUBTYPE_ALAW: WaveFormat.WaveFormatSubFormat
    KSDATAFORMAT_SUBTYPE_MULAW: WaveFormat.WaveFormatSubFormat
    KSDATAFORMAT_SUBTYPE_ADPCM: WaveFormat.WaveFormatSubFormat
    KSDATAFORMAT_SUBTYPE_MPEG: WaveFormat.WaveFormatSubFormat
    FORMAT_TAG_FIELD_NUMBER: _ClassVar[int]
    CHANNELS_FIELD_NUMBER: _ClassVar[int]
    SAMPLES_PER_SEC_FIELD_NUMBER: _ClassVar[int]
    AVG_BYTES_PER_SEC_FIELD_NUMBER: _ClassVar[int]
    BLOCK_ALIGN_FIELD_NUMBER: _ClassVar[int]
    BITS_PER_SAMPLE_FIELD_NUMBER: _ClassVar[int]
    SIZE_BYTES_FIELD_NUMBER: _ClassVar[int]
    SAMPLES_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_MASK_FIELD_NUMBER: _ClassVar[int]
    SUB_FORMAT_FIELD_NUMBER: _ClassVar[int]
    format_tag: int
    channels: int
    samples_per_sec: int
    avg_bytes_per_sec: int
    block_align: int
    bits_per_sample: int
    size_bytes: int
    samples: int
    channel_mask: int
    sub_format: WaveFormat.WaveFormatSubFormat
    def __init__(self, format_tag: _Optional[int] = ..., channels: _Optional[int] = ..., samples_per_sec: _Optional[int] = ..., avg_bytes_per_sec: _Optional[int] = ..., block_align: _Optional[int] = ..., bits_per_sample: _Optional[int] = ..., size_bytes: _Optional[int] = ..., samples: _Optional[int] = ..., channel_mask: _Optional[int] = ..., sub_format: _Optional[_Union[WaveFormat.WaveFormatSubFormat, str]] = ...) -> None: ...

class MemoryAllocationDetails(_message.Message):
    __slots__ = ("available_virtual_mem_mb", "min_guest_mem_mb", "guest_mem_mb", "constrained_by_available_ram", "max_guest_mem_mb", "guest_mem_host_usage_mb", "available_physical_mem_mb", "commit_limit_mb", "commit_mb", "recommended_guest_mem_mb", "pressure_level", "change_source", "skip_reason", "last_lmkd_oom_score")
    class MemoryPressureLevel(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        MEMORY_PRESSURE_UNKNOWN: _ClassVar[MemoryAllocationDetails.MemoryPressureLevel]
        MEMORY_PRESSURE_MODERATE: _ClassVar[MemoryAllocationDetails.MemoryPressureLevel]
        MEMORY_PRESSURE_LOW: _ClassVar[MemoryAllocationDetails.MemoryPressureLevel]
        MEMORY_PRESSURE_CRITICAL: _ClassVar[MemoryAllocationDetails.MemoryPressureLevel]
    MEMORY_PRESSURE_UNKNOWN: MemoryAllocationDetails.MemoryPressureLevel
    MEMORY_PRESSURE_MODERATE: MemoryAllocationDetails.MemoryPressureLevel
    MEMORY_PRESSURE_LOW: MemoryAllocationDetails.MemoryPressureLevel
    MEMORY_PRESSURE_CRITICAL: MemoryAllocationDetails.MemoryPressureLevel
    class MemoryAllocationChangeSource(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        MEMORY_ALLOCATION_CHANGE_SOURCE_UNKNOWN: _ClassVar[MemoryAllocationDetails.MemoryAllocationChangeSource]
        MEMORY_ALLOCATION_CHANGE_SOURCE_INITIAL_ALLOCATION: _ClassVar[MemoryAllocationDetails.MemoryAllocationChangeSource]
        MEMORY_ALLOCATION_CHANGE_SOURCE_TRIM_SIGNAL: _ClassVar[MemoryAllocationDetails.MemoryAllocationChangeSource]
        MEMORY_ALLOCATION_CHANGE_SOURCE_MIN_MEMORY_MODE: _ClassVar[MemoryAllocationDetails.MemoryAllocationChangeSource]
        MEMORY_ALLOCATION_CHANGE_SOURCE_EXIT_MIN_MEMORY_MODE: _ClassVar[MemoryAllocationDetails.MemoryAllocationChangeSource]
        MEMORY_ALLOCATION_CHANGE_SOURCE_LMKD_SIGNAL: _ClassVar[MemoryAllocationDetails.MemoryAllocationChangeSource]
    MEMORY_ALLOCATION_CHANGE_SOURCE_UNKNOWN: MemoryAllocationDetails.MemoryAllocationChangeSource
    MEMORY_ALLOCATION_CHANGE_SOURCE_INITIAL_ALLOCATION: MemoryAllocationDetails.MemoryAllocationChangeSource
    MEMORY_ALLOCATION_CHANGE_SOURCE_TRIM_SIGNAL: MemoryAllocationDetails.MemoryAllocationChangeSource
    MEMORY_ALLOCATION_CHANGE_SOURCE_MIN_MEMORY_MODE: MemoryAllocationDetails.MemoryAllocationChangeSource
    MEMORY_ALLOCATION_CHANGE_SOURCE_EXIT_MIN_MEMORY_MODE: MemoryAllocationDetails.MemoryAllocationChangeSource
    MEMORY_ALLOCATION_CHANGE_SOURCE_LMKD_SIGNAL: MemoryAllocationDetails.MemoryAllocationChangeSource
    class MemoryAllocationSkipReason(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        MEMORY_ALLOCATION_SKIP_REASON_UNKNOWN: _ClassVar[MemoryAllocationDetails.MemoryAllocationSkipReason]
        MEMORY_ALLOCATION_SKIP_REASON_THROTTLED: _ClassVar[MemoryAllocationDetails.MemoryAllocationSkipReason]
        MEMORY_ALLOCATION_SKIP_REASON_LOW_PRIORITY_TRIM: _ClassVar[MemoryAllocationDetails.MemoryAllocationSkipReason]
        MEMORY_ALLOCATION_SKIP_REASON_HOST_LOW_AVAILABLE_MEMORY: _ClassVar[MemoryAllocationDetails.MemoryAllocationSkipReason]
        MEMORY_ALLOCATION_SKIP_REASON_HOST_AVAILABLE_MEMORY_LESS_THAN_BUFFER: _ClassVar[MemoryAllocationDetails.MemoryAllocationSkipReason]
        MEMORY_ALLOCATION_SKIP_REASON_GUEST_MEMORY_AT_MAX_LIMIT: _ClassVar[MemoryAllocationDetails.MemoryAllocationSkipReason]
        MEMORY_ALLOCATION_SKIP_REASON_ADDING_CHUNK_EXCEEDS_MAX_GUEST_MEMORY: _ClassVar[MemoryAllocationDetails.MemoryAllocationSkipReason]
    MEMORY_ALLOCATION_SKIP_REASON_UNKNOWN: MemoryAllocationDetails.MemoryAllocationSkipReason
    MEMORY_ALLOCATION_SKIP_REASON_THROTTLED: MemoryAllocationDetails.MemoryAllocationSkipReason
    MEMORY_ALLOCATION_SKIP_REASON_LOW_PRIORITY_TRIM: MemoryAllocationDetails.MemoryAllocationSkipReason
    MEMORY_ALLOCATION_SKIP_REASON_HOST_LOW_AVAILABLE_MEMORY: MemoryAllocationDetails.MemoryAllocationSkipReason
    MEMORY_ALLOCATION_SKIP_REASON_HOST_AVAILABLE_MEMORY_LESS_THAN_BUFFER: MemoryAllocationDetails.MemoryAllocationSkipReason
    MEMORY_ALLOCATION_SKIP_REASON_GUEST_MEMORY_AT_MAX_LIMIT: MemoryAllocationDetails.MemoryAllocationSkipReason
    MEMORY_ALLOCATION_SKIP_REASON_ADDING_CHUNK_EXCEEDS_MAX_GUEST_MEMORY: MemoryAllocationDetails.MemoryAllocationSkipReason
    AVAILABLE_VIRTUAL_MEM_MB_FIELD_NUMBER: _ClassVar[int]
    MIN_GUEST_MEM_MB_FIELD_NUMBER: _ClassVar[int]
    GUEST_MEM_MB_FIELD_NUMBER: _ClassVar[int]
    CONSTRAINED_BY_AVAILABLE_RAM_FIELD_NUMBER: _ClassVar[int]
    MAX_GUEST_MEM_MB_FIELD_NUMBER: _ClassVar[int]
    GUEST_MEM_HOST_USAGE_MB_FIELD_NUMBER: _ClassVar[int]
    AVAILABLE_PHYSICAL_MEM_MB_FIELD_NUMBER: _ClassVar[int]
    COMMIT_LIMIT_MB_FIELD_NUMBER: _ClassVar[int]
    COMMIT_MB_FIELD_NUMBER: _ClassVar[int]
    RECOMMENDED_GUEST_MEM_MB_FIELD_NUMBER: _ClassVar[int]
    PRESSURE_LEVEL_FIELD_NUMBER: _ClassVar[int]
    CHANGE_SOURCE_FIELD_NUMBER: _ClassVar[int]
    SKIP_REASON_FIELD_NUMBER: _ClassVar[int]
    LAST_LMKD_OOM_SCORE_FIELD_NUMBER: _ClassVar[int]
    available_virtual_mem_mb: int
    min_guest_mem_mb: int
    guest_mem_mb: int
    constrained_by_available_ram: bool
    max_guest_mem_mb: int
    guest_mem_host_usage_mb: int
    available_physical_mem_mb: int
    commit_limit_mb: int
    commit_mb: int
    recommended_guest_mem_mb: int
    pressure_level: MemoryAllocationDetails.MemoryPressureLevel
    change_source: MemoryAllocationDetails.MemoryAllocationChangeSource
    skip_reason: MemoryAllocationDetails.MemoryAllocationSkipReason
    last_lmkd_oom_score: int
    def __init__(self, available_virtual_mem_mb: _Optional[int] = ..., min_guest_mem_mb: _Optional[int] = ..., guest_mem_mb: _Optional[int] = ..., constrained_by_available_ram: _Optional[bool] = ..., max_guest_mem_mb: _Optional[int] = ..., guest_mem_host_usage_mb: _Optional[int] = ..., available_physical_mem_mb: _Optional[int] = ..., commit_limit_mb: _Optional[int] = ..., commit_mb: _Optional[int] = ..., recommended_guest_mem_mb: _Optional[int] = ..., pressure_level: _Optional[_Union[MemoryAllocationDetails.MemoryPressureLevel, str]] = ..., change_source: _Optional[_Union[MemoryAllocationDetails.MemoryAllocationChangeSource, str]] = ..., skip_reason: _Optional[_Union[MemoryAllocationDetails.MemoryAllocationSkipReason, str]] = ..., last_lmkd_oom_score: _Optional[int] = ...) -> None: ...

class DpapiErrorDetails(_message.Message):
    __slots__ = ("error_code",)
    ERROR_CODE_FIELD_NUMBER: _ClassVar[int]
    error_code: int
    def __init__(self, error_code: _Optional[int] = ...) -> None: ...

class DpapiRetryDetails(_message.Message):
    __slots__ = ("attempt_count", "operation")
    class DpapiOperation(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        DPAPI_OPERATION_UNSPECIFIED: _ClassVar[DpapiRetryDetails.DpapiOperation]
        DPAPI_OPERATION_DECRYPT: _ClassVar[DpapiRetryDetails.DpapiOperation]
        DPAPI_OPERATION_ENCRYPT: _ClassVar[DpapiRetryDetails.DpapiOperation]
    DPAPI_OPERATION_UNSPECIFIED: DpapiRetryDetails.DpapiOperation
    DPAPI_OPERATION_DECRYPT: DpapiRetryDetails.DpapiOperation
    DPAPI_OPERATION_ENCRYPT: DpapiRetryDetails.DpapiOperation
    ATTEMPT_COUNT_FIELD_NUMBER: _ClassVar[int]
    OPERATION_FIELD_NUMBER: _ClassVar[int]
    attempt_count: int
    operation: DpapiRetryDetails.DpapiOperation
    def __init__(self, attempt_count: _Optional[int] = ..., operation: _Optional[_Union[DpapiRetryDetails.DpapiOperation, str]] = ...) -> None: ...

class PowerSourceDetails(_message.Message):
    __slots__ = ("is_battery_powered", "energy_saver_activated")
    IS_BATTERY_POWERED_FIELD_NUMBER: _ClassVar[int]
    ENERGY_SAVER_ACTIVATED_FIELD_NUMBER: _ClassVar[int]
    is_battery_powered: bool
    energy_saver_activated: bool
    def __init__(self, is_battery_powered: _Optional[bool] = ..., energy_saver_activated: _Optional[bool] = ...) -> None: ...

class Statistics(_message.Message):
    __slots__ = ("num_values", "mean", "scaled_variance", "kll_sketch")
    NUM_VALUES_FIELD_NUMBER: _ClassVar[int]
    MEAN_FIELD_NUMBER: _ClassVar[int]
    SCALED_VARIANCE_FIELD_NUMBER: _ClassVar[int]
    KLL_SKETCH_FIELD_NUMBER: _ClassVar[int]
    num_values: int
    mean: float
    scaled_variance: float
    kll_sketch: _aggregator_pb2.AggregatorStateProto
    def __init__(self, num_values: _Optional[int] = ..., mean: _Optional[float] = ..., scaled_variance: _Optional[float] = ..., kll_sketch: _Optional[_Union[_aggregator_pb2.AggregatorStateProto, _Mapping]] = ...) -> None: ...

class SystemNetworkDetails(_message.Message):
    __slots__ = ("internet_health_check_connectivity_state", "network_interface_connectivity_state")
    INTERNET_HEALTH_CHECK_CONNECTIVITY_STATE_FIELD_NUMBER: _ClassVar[int]
    NETWORK_INTERFACE_CONNECTIVITY_STATE_FIELD_NUMBER: _ClassVar[int]
    internet_health_check_connectivity_state: InternetConnectivityState
    network_interface_connectivity_state: InternetConnectivityState
    def __init__(self, internet_health_check_connectivity_state: _Optional[_Union[InternetConnectivityState, str]] = ..., network_interface_connectivity_state: _Optional[_Union[InternetConnectivityState, str]] = ...) -> None: ...

class VulkanDetails(_message.Message):
    __slots__ = ("implicit_instance_layers",)
    IMPLICIT_INSTANCE_LAYERS_FIELD_NUMBER: _ClassVar[int]
    implicit_instance_layers: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, implicit_instance_layers: _Optional[_Iterable[str]] = ...) -> None: ...

class EmulatorDllDetails(_message.Message):
    __slots__ = ("dll_base_name",)
    DLL_BASE_NAME_FIELD_NUMBER: _ClassVar[int]
    dll_base_name: str
    def __init__(self, dll_base_name: _Optional[str] = ...) -> None: ...

class TSExecutionDetails(_message.Message):
    __slots__ = ("nonce", "android_user_id")
    NONCE_FIELD_NUMBER: _ClassVar[int]
    ANDROID_USER_ID_FIELD_NUMBER: _ClassVar[int]
    nonce: str
    android_user_id: int
    def __init__(self, nonce: _Optional[str] = ..., android_user_id: _Optional[int] = ...) -> None: ...

class GpuRetrievalDetails(_message.Message):
    __slots__ = ("dxgi_adapters", "vulkan_devices")
    class DxgiAdapter(_message.Message):
        __slots__ = ("name", "luid", "device_id", "vendor_id", "driver_version")
        NAME_FIELD_NUMBER: _ClassVar[int]
        LUID_FIELD_NUMBER: _ClassVar[int]
        DEVICE_ID_FIELD_NUMBER: _ClassVar[int]
        VENDOR_ID_FIELD_NUMBER: _ClassVar[int]
        DRIVER_VERSION_FIELD_NUMBER: _ClassVar[int]
        name: str
        luid: int
        device_id: int
        vendor_id: int
        driver_version: str
        def __init__(self, name: _Optional[str] = ..., luid: _Optional[int] = ..., device_id: _Optional[int] = ..., vendor_id: _Optional[int] = ..., driver_version: _Optional[str] = ...) -> None: ...
    class VulkanDevice(_message.Message):
        __slots__ = ("name", "luid", "driver_version", "discrete", "device_id", "vendor_id")
        NAME_FIELD_NUMBER: _ClassVar[int]
        LUID_FIELD_NUMBER: _ClassVar[int]
        DRIVER_VERSION_FIELD_NUMBER: _ClassVar[int]
        DISCRETE_FIELD_NUMBER: _ClassVar[int]
        DEVICE_ID_FIELD_NUMBER: _ClassVar[int]
        VENDOR_ID_FIELD_NUMBER: _ClassVar[int]
        name: str
        luid: int
        driver_version: int
        discrete: bool
        device_id: int
        vendor_id: int
        def __init__(self, name: _Optional[str] = ..., luid: _Optional[int] = ..., driver_version: _Optional[int] = ..., discrete: _Optional[bool] = ..., device_id: _Optional[int] = ..., vendor_id: _Optional[int] = ...) -> None: ...
    DXGI_ADAPTERS_FIELD_NUMBER: _ClassVar[int]
    VULKAN_DEVICES_FIELD_NUMBER: _ClassVar[int]
    dxgi_adapters: _containers.RepeatedCompositeFieldContainer[GpuRetrievalDetails.DxgiAdapter]
    vulkan_devices: _containers.RepeatedCompositeFieldContainer[GpuRetrievalDetails.VulkanDevice]
    def __init__(self, dxgi_adapters: _Optional[_Iterable[_Union[GpuRetrievalDetails.DxgiAdapter, _Mapping]]] = ..., vulkan_devices: _Optional[_Iterable[_Union[GpuRetrievalDetails.VulkanDevice, _Mapping]]] = ...) -> None: ...

class GpuMemoryDetails(_message.Message):
    __slots__ = ("device_results",)
    class TypeResult(_message.Message):
        __slots__ = ("type_index", "regular", "standard", "host", "reverse")
        TYPE_INDEX_FIELD_NUMBER: _ClassVar[int]
        REGULAR_FIELD_NUMBER: _ClassVar[int]
        STANDARD_FIELD_NUMBER: _ClassVar[int]
        HOST_FIELD_NUMBER: _ClassVar[int]
        REVERSE_FIELD_NUMBER: _ClassVar[int]
        type_index: int
        regular: bool
        standard: bool
        host: bool
        reverse: bool
        def __init__(self, type_index: _Optional[int] = ..., regular: _Optional[bool] = ..., standard: _Optional[bool] = ..., host: _Optional[bool] = ..., reverse: _Optional[bool] = ...) -> None: ...
    class DeviceResult(_message.Message):
        __slots__ = ("vk_gpu_name", "vk_api_version", "vk_driver_version", "vk_device_type", "num_types", "type_results")
        VK_GPU_NAME_FIELD_NUMBER: _ClassVar[int]
        VK_API_VERSION_FIELD_NUMBER: _ClassVar[int]
        VK_DRIVER_VERSION_FIELD_NUMBER: _ClassVar[int]
        VK_DEVICE_TYPE_FIELD_NUMBER: _ClassVar[int]
        NUM_TYPES_FIELD_NUMBER: _ClassVar[int]
        TYPE_RESULTS_FIELD_NUMBER: _ClassVar[int]
        vk_gpu_name: str
        vk_api_version: int
        vk_driver_version: int
        vk_device_type: int
        num_types: int
        type_results: _containers.RepeatedCompositeFieldContainer[GpuMemoryDetails.TypeResult]
        def __init__(self, vk_gpu_name: _Optional[str] = ..., vk_api_version: _Optional[int] = ..., vk_driver_version: _Optional[int] = ..., vk_device_type: _Optional[int] = ..., num_types: _Optional[int] = ..., type_results: _Optional[_Iterable[_Union[GpuMemoryDetails.TypeResult, _Mapping]]] = ...) -> None: ...
    DEVICE_RESULTS_FIELD_NUMBER: _ClassVar[int]
    device_results: _containers.RepeatedCompositeFieldContainer[GpuMemoryDetails.DeviceResult]
    def __init__(self, device_results: _Optional[_Iterable[_Union[GpuMemoryDetails.DeviceResult, _Mapping]]] = ...) -> None: ...

class VulkanOutOfMemoryDetails(_message.Message):
    __slots__ = ("vulkan_result", "vulkan_command_op_code", "function", "line_number", "allocation_size")
    VULKAN_RESULT_FIELD_NUMBER: _ClassVar[int]
    VULKAN_COMMAND_OP_CODE_FIELD_NUMBER: _ClassVar[int]
    FUNCTION_FIELD_NUMBER: _ClassVar[int]
    LINE_NUMBER_FIELD_NUMBER: _ClassVar[int]
    ALLOCATION_SIZE_FIELD_NUMBER: _ClassVar[int]
    vulkan_result: int
    vulkan_command_op_code: int
    function: str
    line_number: int
    allocation_size: int
    def __init__(self, vulkan_result: _Optional[int] = ..., vulkan_command_op_code: _Optional[int] = ..., function: _Optional[str] = ..., line_number: _Optional[int] = ..., allocation_size: _Optional[int] = ...) -> None: ...

class GameSessionDetails(_message.Message):
    __slots__ = ("game_session_id",)
    GAME_SESSION_ID_FIELD_NUMBER: _ClassVar[int]
    game_session_id: str
    def __init__(self, game_session_id: _Optional[str] = ...) -> None: ...

class AudioHalSmoothnessDetails(_message.Message):
    __slots__ = ("underruns", "overruns", "total_writes", "frames_written", "frames_dropped", "elapsed_gametime_sec", "audio_card_index")
    UNDERRUNS_FIELD_NUMBER: _ClassVar[int]
    OVERRUNS_FIELD_NUMBER: _ClassVar[int]
    TOTAL_WRITES_FIELD_NUMBER: _ClassVar[int]
    FRAMES_WRITTEN_FIELD_NUMBER: _ClassVar[int]
    FRAMES_DROPPED_FIELD_NUMBER: _ClassVar[int]
    ELAPSED_GAMETIME_SEC_FIELD_NUMBER: _ClassVar[int]
    AUDIO_CARD_INDEX_FIELD_NUMBER: _ClassVar[int]
    underruns: int
    overruns: int
    total_writes: int
    frames_written: int
    frames_dropped: int
    elapsed_gametime_sec: int
    audio_card_index: int
    def __init__(self, underruns: _Optional[int] = ..., overruns: _Optional[int] = ..., total_writes: _Optional[int] = ..., frames_written: _Optional[int] = ..., frames_dropped: _Optional[int] = ..., elapsed_gametime_sec: _Optional[int] = ..., audio_card_index: _Optional[int] = ...) -> None: ...

class TextureDetails(_message.Message):
    __slots__ = ("input_format", "output_format", "size_bucket", "block_size_bucket", "alpha_bit_depth")
    INPUT_FORMAT_FIELD_NUMBER: _ClassVar[int]
    OUTPUT_FORMAT_FIELD_NUMBER: _ClassVar[int]
    SIZE_BUCKET_FIELD_NUMBER: _ClassVar[int]
    BLOCK_SIZE_BUCKET_FIELD_NUMBER: _ClassVar[int]
    ALPHA_BIT_DEPTH_FIELD_NUMBER: _ClassVar[int]
    input_format: TextureFormat
    output_format: TextureFormat
    size_bucket: TextureSizeBucket
    block_size_bucket: TextureBlockSizeBucket
    alpha_bit_depth: int
    def __init__(self, input_format: _Optional[_Union[TextureFormat, str]] = ..., output_format: _Optional[_Union[TextureFormat, str]] = ..., size_bucket: _Optional[_Union[TextureSizeBucket, str]] = ..., block_size_bucket: _Optional[_Union[TextureBlockSizeBucket, str]] = ..., alpha_bit_depth: _Optional[int] = ...) -> None: ...

class VulkanErrorDetails(_message.Message):
    __slots__ = ("vulkan_result", "vulkan_command_op_code", "function", "line_number")
    VULKAN_RESULT_FIELD_NUMBER: _ClassVar[int]
    VULKAN_COMMAND_OP_CODE_FIELD_NUMBER: _ClassVar[int]
    FUNCTION_FIELD_NUMBER: _ClassVar[int]
    LINE_NUMBER_FIELD_NUMBER: _ClassVar[int]
    vulkan_result: int
    vulkan_command_op_code: int
    function: str
    line_number: int
    def __init__(self, vulkan_result: _Optional[int] = ..., vulkan_command_op_code: _Optional[int] = ..., function: _Optional[str] = ..., line_number: _Optional[int] = ...) -> None: ...

class TscOffsetDetails(_message.Message):
    __slots__ = ("tsc_frequency", "offsets")
    TSC_FREQUENCY_FIELD_NUMBER: _ClassVar[int]
    OFFSETS_FIELD_NUMBER: _ClassVar[int]
    tsc_frequency: int
    offsets: _containers.RepeatedScalarFieldContainer[int]
    def __init__(self, tsc_frequency: _Optional[int] = ..., offsets: _Optional[_Iterable[int]] = ...) -> None: ...

class ServerNotificationDetails(_message.Message):
    __slots__ = ("notification_id", "campaign_id")
    NOTIFICATION_ID_FIELD_NUMBER: _ClassVar[int]
    CAMPAIGN_ID_FIELD_NUMBER: _ClassVar[int]
    notification_id: str
    campaign_id: str
    def __init__(self, notification_id: _Optional[str] = ..., campaign_id: _Optional[str] = ...) -> None: ...

class GenericNotificationDetails(_message.Message):
    __slots__ = ("toast_notification_category",)
    TOAST_NOTIFICATION_CATEGORY_FIELD_NUMBER: _ClassVar[int]
    toast_notification_category: ToastNotificationCategory
    def __init__(self, toast_notification_category: _Optional[_Union[ToastNotificationCategory, str]] = ...) -> None: ...

class SelfAuditTestDetails(_message.Message):
    __slots__ = ("test_id", "did_pass")
    TEST_ID_FIELD_NUMBER: _ClassVar[int]
    DID_PASS_FIELD_NUMBER: _ClassVar[int]
    test_id: str
    did_pass: bool
    def __init__(self, test_id: _Optional[str] = ..., did_pass: _Optional[bool] = ...) -> None: ...

class SelfAuditExecutionDetails(_message.Message):
    __slots__ = ("package_name", "version_code", "test_results")
    PACKAGE_NAME_FIELD_NUMBER: _ClassVar[int]
    VERSION_CODE_FIELD_NUMBER: _ClassVar[int]
    TEST_RESULTS_FIELD_NUMBER: _ClassVar[int]
    package_name: str
    version_code: str
    test_results: _containers.RepeatedCompositeFieldContainer[SelfAuditTestDetails]
    def __init__(self, package_name: _Optional[str] = ..., version_code: _Optional[str] = ..., test_results: _Optional[_Iterable[_Union[SelfAuditTestDetails, _Mapping]]] = ...) -> None: ...

class SelfAuditTestSessionDetails(_message.Message):
    __slots__ = ("completed_test_executions", "tests_executed", "unique_packages_tested", "unique_binaries_tested")
    COMPLETED_TEST_EXECUTIONS_FIELD_NUMBER: _ClassVar[int]
    TESTS_EXECUTED_FIELD_NUMBER: _ClassVar[int]
    UNIQUE_PACKAGES_TESTED_FIELD_NUMBER: _ClassVar[int]
    UNIQUE_BINARIES_TESTED_FIELD_NUMBER: _ClassVar[int]
    completed_test_executions: int
    tests_executed: int
    unique_packages_tested: int
    unique_binaries_tested: int
    def __init__(self, completed_test_executions: _Optional[int] = ..., tests_executed: _Optional[int] = ..., unique_packages_tested: _Optional[int] = ..., unique_binaries_tested: _Optional[int] = ...) -> None: ...

class PartnerTrackingDetails(_message.Message):
    __slots__ = ("rlz_device_id", "brand_code")
    RLZ_DEVICE_ID_FIELD_NUMBER: _ClassVar[int]
    BRAND_CODE_FIELD_NUMBER: _ClassVar[int]
    rlz_device_id: str
    brand_code: str
    def __init__(self, rlz_device_id: _Optional[str] = ..., brand_code: _Optional[str] = ...) -> None: ...

class BattlestarInstallerStartupDetails(_message.Message):
    __slots__ = ("has_existing_install", "is_admin")
    HAS_EXISTING_INSTALL_FIELD_NUMBER: _ClassVar[int]
    IS_ADMIN_FIELD_NUMBER: _ClassVar[int]
    has_existing_install: bool
    is_admin: bool
    def __init__(self, has_existing_install: _Optional[bool] = ..., is_admin: _Optional[bool] = ...) -> None: ...

class BattlestarInstallerCancelRequestDetails(_message.Message):
    __slots__ = ("bytes_downloaded",)
    BYTES_DOWNLOADED_FIELD_NUMBER: _ClassVar[int]
    bytes_downloaded: int
    def __init__(self, bytes_downloaded: _Optional[int] = ...) -> None: ...

class BattlestarInstallerDetails(_message.Message):
    __slots__ = ("startup", "install_folder_type", "window_closed_stage", "cancel_request", "installer_id", "installer_release_invariants", "product_release_info", "installer_experiment_info", "install_in_system_drive", "invalid_install_location_reason")
    class InvalidInstallLocationReason(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        INVALID_INSTALL_LOCATION_REASON_UNKNOWN: _ClassVar[BattlestarInstallerDetails.InvalidInstallLocationReason]
        INVALID_INSTALL_LOCATION_REASON_INVALID_LOCATION: _ClassVar[BattlestarInstallerDetails.InvalidInstallLocationReason]
        INVALID_INSTALL_LOCATION_REASON_INSIDE_PROGRAM_FILES: _ClassVar[BattlestarInstallerDetails.InvalidInstallLocationReason]
    INVALID_INSTALL_LOCATION_REASON_UNKNOWN: BattlestarInstallerDetails.InvalidInstallLocationReason
    INVALID_INSTALL_LOCATION_REASON_INVALID_LOCATION: BattlestarInstallerDetails.InvalidInstallLocationReason
    INVALID_INSTALL_LOCATION_REASON_INSIDE_PROGRAM_FILES: BattlestarInstallerDetails.InvalidInstallLocationReason
    class InstallerExperimentInfo(_message.Message):
        __slots__ = ("require_gds_install", "enable_phenotype_client")
        class FeatureStatus(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
            __slots__ = ()
            FEATURE_STATUS_UNKNOWN: _ClassVar[BattlestarInstallerDetails.InstallerExperimentInfo.FeatureStatus]
            FEATURE_STATUS_DISABLED: _ClassVar[BattlestarInstallerDetails.InstallerExperimentInfo.FeatureStatus]
            FEATURE_STATUS_DISABLED_CONTROL: _ClassVar[BattlestarInstallerDetails.InstallerExperimentInfo.FeatureStatus]
            FEATURE_STATUS_ENABLED: _ClassVar[BattlestarInstallerDetails.InstallerExperimentInfo.FeatureStatus]
        FEATURE_STATUS_UNKNOWN: BattlestarInstallerDetails.InstallerExperimentInfo.FeatureStatus
        FEATURE_STATUS_DISABLED: BattlestarInstallerDetails.InstallerExperimentInfo.FeatureStatus
        FEATURE_STATUS_DISABLED_CONTROL: BattlestarInstallerDetails.InstallerExperimentInfo.FeatureStatus
        FEATURE_STATUS_ENABLED: BattlestarInstallerDetails.InstallerExperimentInfo.FeatureStatus
        REQUIRE_GDS_INSTALL_FIELD_NUMBER: _ClassVar[int]
        ENABLE_PHENOTYPE_CLIENT_FIELD_NUMBER: _ClassVar[int]
        require_gds_install: BattlestarInstallerDetails.InstallerExperimentInfo.FeatureStatus
        enable_phenotype_client: BattlestarInstallerDetails.InstallerExperimentInfo.FeatureStatus
        def __init__(self, require_gds_install: _Optional[_Union[BattlestarInstallerDetails.InstallerExperimentInfo.FeatureStatus, str]] = ..., enable_phenotype_client: _Optional[_Union[BattlestarInstallerDetails.InstallerExperimentInfo.FeatureStatus, str]] = ...) -> None: ...
    STARTUP_FIELD_NUMBER: _ClassVar[int]
    INSTALL_FOLDER_TYPE_FIELD_NUMBER: _ClassVar[int]
    WINDOW_CLOSED_STAGE_FIELD_NUMBER: _ClassVar[int]
    CANCEL_REQUEST_FIELD_NUMBER: _ClassVar[int]
    INSTALLER_ID_FIELD_NUMBER: _ClassVar[int]
    INSTALLER_RELEASE_INVARIANTS_FIELD_NUMBER: _ClassVar[int]
    PRODUCT_RELEASE_INFO_FIELD_NUMBER: _ClassVar[int]
    INSTALLER_EXPERIMENT_INFO_FIELD_NUMBER: _ClassVar[int]
    INSTALL_IN_SYSTEM_DRIVE_FIELD_NUMBER: _ClassVar[int]
    INVALID_INSTALL_LOCATION_REASON_FIELD_NUMBER: _ClassVar[int]
    startup: BattlestarInstallerStartupDetails
    install_folder_type: BattlestarInstallerFolderType
    window_closed_stage: BattlestarInstallerWindowClosedStage
    cancel_request: BattlestarInstallerCancelRequestDetails
    installer_id: str
    installer_release_invariants: ReleaseInvariants
    product_release_info: ReleaseInvariants
    installer_experiment_info: BattlestarInstallerDetails.InstallerExperimentInfo
    install_in_system_drive: bool
    invalid_install_location_reason: BattlestarInstallerDetails.InvalidInstallLocationReason
    def __init__(self, startup: _Optional[_Union[BattlestarInstallerStartupDetails, _Mapping]] = ..., install_folder_type: _Optional[_Union[BattlestarInstallerFolderType, str]] = ..., window_closed_stage: _Optional[_Union[BattlestarInstallerWindowClosedStage, str]] = ..., cancel_request: _Optional[_Union[BattlestarInstallerCancelRequestDetails, _Mapping]] = ..., installer_id: _Optional[str] = ..., installer_release_invariants: _Optional[_Union[ReleaseInvariants, _Mapping]] = ..., product_release_info: _Optional[_Union[ReleaseInvariants, _Mapping]] = ..., installer_experiment_info: _Optional[_Union[BattlestarInstallerDetails.InstallerExperimentInfo, _Mapping]] = ..., install_in_system_drive: _Optional[bool] = ..., invalid_install_location_reason: _Optional[_Union[BattlestarInstallerDetails.InvalidInstallLocationReason, str]] = ...) -> None: ...

class GoogleUpdaterDetails(_message.Message):
    __slots__ = ("client_version", "cohort_tag")
    CLIENT_VERSION_FIELD_NUMBER: _ClassVar[int]
    COHORT_TAG_FIELD_NUMBER: _ClassVar[int]
    client_version: str
    cohort_tag: str
    def __init__(self, client_version: _Optional[str] = ..., cohort_tag: _Optional[str] = ...) -> None: ...

class BattlestarUpdateDetails(_message.Message):
    __slots__ = ("applicator_version", "install_folder_type", "install_in_system_drive")
    APPLICATOR_VERSION_FIELD_NUMBER: _ClassVar[int]
    INSTALL_FOLDER_TYPE_FIELD_NUMBER: _ClassVar[int]
    INSTALL_IN_SYSTEM_DRIVE_FIELD_NUMBER: _ClassVar[int]
    applicator_version: str
    install_folder_type: BattlestarInstallerFolderType
    install_in_system_drive: bool
    def __init__(self, applicator_version: _Optional[str] = ..., install_folder_type: _Optional[_Union[BattlestarInstallerFolderType, str]] = ..., install_in_system_drive: _Optional[bool] = ...) -> None: ...

class GuestPsi(_message.Message):
    __slots__ = ("avg_stalling_percentage_10_seconds", "avg_stalling_percentage_60_seconds", "avg_stalling_percentage_300_seconds")
    AVG_STALLING_PERCENTAGE_10_SECONDS_FIELD_NUMBER: _ClassVar[int]
    AVG_STALLING_PERCENTAGE_60_SECONDS_FIELD_NUMBER: _ClassVar[int]
    AVG_STALLING_PERCENTAGE_300_SECONDS_FIELD_NUMBER: _ClassVar[int]
    avg_stalling_percentage_10_seconds: float
    avg_stalling_percentage_60_seconds: float
    avg_stalling_percentage_300_seconds: float
    def __init__(self, avg_stalling_percentage_10_seconds: _Optional[float] = ..., avg_stalling_percentage_60_seconds: _Optional[float] = ..., avg_stalling_percentage_300_seconds: _Optional[float] = ...) -> None: ...

class GuestPsiDetails(_message.Message):
    __slots__ = ("memory_full", "memory_some", "io_full", "io_some", "cpu_some")
    MEMORY_FULL_FIELD_NUMBER: _ClassVar[int]
    MEMORY_SOME_FIELD_NUMBER: _ClassVar[int]
    IO_FULL_FIELD_NUMBER: _ClassVar[int]
    IO_SOME_FIELD_NUMBER: _ClassVar[int]
    CPU_SOME_FIELD_NUMBER: _ClassVar[int]
    memory_full: GuestPsi
    memory_some: GuestPsi
    io_full: GuestPsi
    io_some: GuestPsi
    cpu_some: GuestPsi
    def __init__(self, memory_full: _Optional[_Union[GuestPsi, _Mapping]] = ..., memory_some: _Optional[_Union[GuestPsi, _Mapping]] = ..., io_full: _Optional[_Union[GuestPsi, _Mapping]] = ..., io_some: _Optional[_Union[GuestPsi, _Mapping]] = ..., cpu_some: _Optional[_Union[GuestPsi, _Mapping]] = ...) -> None: ...

class GameLaunchDetails(_message.Message):
    __slots__ = ("android_screen_resolution", "host_display_resolution", "window_mode", "launch_source", "refresh_rate", "running_game_count", "android_users_running_any_game_count", "android_users_running_same_game_count")
    ANDROID_SCREEN_RESOLUTION_FIELD_NUMBER: _ClassVar[int]
    HOST_DISPLAY_RESOLUTION_FIELD_NUMBER: _ClassVar[int]
    WINDOW_MODE_FIELD_NUMBER: _ClassVar[int]
    LAUNCH_SOURCE_FIELD_NUMBER: _ClassVar[int]
    REFRESH_RATE_FIELD_NUMBER: _ClassVar[int]
    RUNNING_GAME_COUNT_FIELD_NUMBER: _ClassVar[int]
    ANDROID_USERS_RUNNING_ANY_GAME_COUNT_FIELD_NUMBER: _ClassVar[int]
    ANDROID_USERS_RUNNING_SAME_GAME_COUNT_FIELD_NUMBER: _ClassVar[int]
    android_screen_resolution: int
    host_display_resolution: int
    window_mode: WindowMode
    launch_source: LaunchGameSource
    refresh_rate: int
    running_game_count: int
    android_users_running_any_game_count: int
    android_users_running_same_game_count: int
    def __init__(self, android_screen_resolution: _Optional[int] = ..., host_display_resolution: _Optional[int] = ..., window_mode: _Optional[_Union[WindowMode, str]] = ..., launch_source: _Optional[_Union[LaunchGameSource, str]] = ..., refresh_rate: _Optional[int] = ..., running_game_count: _Optional[int] = ..., android_users_running_any_game_count: _Optional[int] = ..., android_users_running_same_game_count: _Optional[int] = ...) -> None: ...

class AppLauncherDetails(_message.Message):
    __slots__ = ("launch_source", "library_count")
    LAUNCH_SOURCE_FIELD_NUMBER: _ClassVar[int]
    LIBRARY_COUNT_FIELD_NUMBER: _ClassVar[int]
    launch_source: LaunchGameSource
    library_count: int
    def __init__(self, launch_source: _Optional[_Union[LaunchGameSource, str]] = ..., library_count: _Optional[int] = ...) -> None: ...

class CompatibilityStateDetails(_message.Message):
    __slots__ = ("incoming_hypervisor", "first_installed_hypervisor", "last_installed_hypervisor", "onboarding_method", "bios_v12n_set_status", "ghaxm_exit_code_before_game_played", "ghaxm_incompatibility_reason")
    INCOMING_HYPERVISOR_FIELD_NUMBER: _ClassVar[int]
    FIRST_INSTALLED_HYPERVISOR_FIELD_NUMBER: _ClassVar[int]
    LAST_INSTALLED_HYPERVISOR_FIELD_NUMBER: _ClassVar[int]
    ONBOARDING_METHOD_FIELD_NUMBER: _ClassVar[int]
    BIOS_V12N_SET_STATUS_FIELD_NUMBER: _ClassVar[int]
    GHAXM_EXIT_CODE_BEFORE_GAME_PLAYED_FIELD_NUMBER: _ClassVar[int]
    GHAXM_INCOMPATIBILITY_REASON_FIELD_NUMBER: _ClassVar[int]
    incoming_hypervisor: HypervisorType
    first_installed_hypervisor: HypervisorType
    last_installed_hypervisor: HypervisorType
    onboarding_method: OnboardingMethod
    bios_v12n_set_status: BiosV12nStatus
    ghaxm_exit_code_before_game_played: int
    ghaxm_incompatibility_reason: GhaxmIncompatibilityReason
    def __init__(self, incoming_hypervisor: _Optional[_Union[HypervisorType, str]] = ..., first_installed_hypervisor: _Optional[_Union[HypervisorType, str]] = ..., last_installed_hypervisor: _Optional[_Union[HypervisorType, str]] = ..., onboarding_method: _Optional[_Union[OnboardingMethod, str]] = ..., bios_v12n_set_status: _Optional[_Union[BiosV12nStatus, str]] = ..., ghaxm_exit_code_before_game_played: _Optional[int] = ..., ghaxm_incompatibility_reason: _Optional[_Union[GhaxmIncompatibilityReason, str]] = ...) -> None: ...

class BlueScreenDetails(_message.Message):
    __slots__ = ("bss_lockfile_present", "emulator_lockfile_present")
    BSS_LOCKFILE_PRESENT_FIELD_NUMBER: _ClassVar[int]
    EMULATOR_LOCKFILE_PRESENT_FIELD_NUMBER: _ClassVar[int]
    bss_lockfile_present: bool
    emulator_lockfile_present: bool
    def __init__(self, bss_lockfile_present: _Optional[bool] = ..., emulator_lockfile_present: _Optional[bool] = ...) -> None: ...

class EmulatorFrameTimeDetails(_message.Message):
    __slots__ = ("is_user_driven",)
    IS_USER_DRIVEN_FIELD_NUMBER: _ClassVar[int]
    is_user_driven: bool
    def __init__(self, is_user_driven: _Optional[bool] = ...) -> None: ...

class DeepLinkDetails(_message.Message):
    __slots__ = ("referrer", "install_intent_contained", "for_hypervisor_continuation", "url", "document_referrer", "source_path")
    REFERRER_FIELD_NUMBER: _ClassVar[int]
    INSTALL_INTENT_CONTAINED_FIELD_NUMBER: _ClassVar[int]
    FOR_HYPERVISOR_CONTINUATION_FIELD_NUMBER: _ClassVar[int]
    URL_FIELD_NUMBER: _ClassVar[int]
    DOCUMENT_REFERRER_FIELD_NUMBER: _ClassVar[int]
    SOURCE_PATH_FIELD_NUMBER: _ClassVar[int]
    referrer: str
    install_intent_contained: bool
    for_hypervisor_continuation: bool
    url: str
    document_referrer: str
    source_path: str
    def __init__(self, referrer: _Optional[str] = ..., install_intent_contained: _Optional[bool] = ..., for_hypervisor_continuation: _Optional[bool] = ..., url: _Optional[str] = ..., document_referrer: _Optional[str] = ..., source_path: _Optional[str] = ...) -> None: ...

class AndroidNotificationDetails(_message.Message):
    __slots__ = ("was_notification_game_running", "is_notification_shown_as_popup", "is_full_screen_app_session", "notification_id")
    WAS_NOTIFICATION_GAME_RUNNING_FIELD_NUMBER: _ClassVar[int]
    IS_NOTIFICATION_SHOWN_AS_POPUP_FIELD_NUMBER: _ClassVar[int]
    IS_FULL_SCREEN_APP_SESSION_FIELD_NUMBER: _ClassVar[int]
    NOTIFICATION_ID_FIELD_NUMBER: _ClassVar[int]
    was_notification_game_running: bool
    is_notification_shown_as_popup: bool
    is_full_screen_app_session: bool
    notification_id: str
    def __init__(self, was_notification_game_running: _Optional[bool] = ..., is_notification_shown_as_popup: _Optional[bool] = ..., is_full_screen_app_session: _Optional[bool] = ..., notification_id: _Optional[str] = ...) -> None: ...

class VmSnapshotFailureDetails(_message.Message):
    __slots__ = ("snapshot_failure_reasons", "restore_failure_reasons")
    class SnapshotFailureReason(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        SNAPSHOT_FAILURE_REASON_UNKNOWN: _ClassVar[VmSnapshotFailureDetails.SnapshotFailureReason]
        SNAPSHOT_FAILURE_REASON_SLEEP_GPU_FAILED: _ClassVar[VmSnapshotFailureDetails.SnapshotFailureReason]
        SNAPSHOT_FAILURE_REASON_SLEEP_VM_FAILED: _ClassVar[VmSnapshotFailureDetails.SnapshotFailureReason]
        SNAPSHOT_FAILURE_REASON_SNAPSHOT_VM_FAILED: _ClassVar[VmSnapshotFailureDetails.SnapshotFailureReason]
        SNAPSHOT_FAILURE_REASON_KILL_VM_FAILED: _ClassVar[VmSnapshotFailureDetails.SnapshotFailureReason]
        SNAPSHOT_FAILURE_REASON_FAILED_TO_REMOVE_SNAPSHOT_DIRECTORY: _ClassVar[VmSnapshotFailureDetails.SnapshotFailureReason]
        SNAPSHOT_FAILURE_REASON_SLEEP_GPU_IPC_RETURNED_FAILURE: _ClassVar[VmSnapshotFailureDetails.SnapshotFailureReason]
        SNAPSHOT_FAILURE_REASON_INSUFFICIENT_FREE_DISK_SPACE: _ClassVar[VmSnapshotFailureDetails.SnapshotFailureReason]
        SNAPSHOT_FAILURE_REASON_VM_KILLED_BUT_EXITED_UNHEALTHY: _ClassVar[VmSnapshotFailureDetails.SnapshotFailureReason]
        SNAPSHOT_FAILURE_REASON_VM_KILLED_BUT_TIMED_OUT: _ClassVar[VmSnapshotFailureDetails.SnapshotFailureReason]
    SNAPSHOT_FAILURE_REASON_UNKNOWN: VmSnapshotFailureDetails.SnapshotFailureReason
    SNAPSHOT_FAILURE_REASON_SLEEP_GPU_FAILED: VmSnapshotFailureDetails.SnapshotFailureReason
    SNAPSHOT_FAILURE_REASON_SLEEP_VM_FAILED: VmSnapshotFailureDetails.SnapshotFailureReason
    SNAPSHOT_FAILURE_REASON_SNAPSHOT_VM_FAILED: VmSnapshotFailureDetails.SnapshotFailureReason
    SNAPSHOT_FAILURE_REASON_KILL_VM_FAILED: VmSnapshotFailureDetails.SnapshotFailureReason
    SNAPSHOT_FAILURE_REASON_FAILED_TO_REMOVE_SNAPSHOT_DIRECTORY: VmSnapshotFailureDetails.SnapshotFailureReason
    SNAPSHOT_FAILURE_REASON_SLEEP_GPU_IPC_RETURNED_FAILURE: VmSnapshotFailureDetails.SnapshotFailureReason
    SNAPSHOT_FAILURE_REASON_INSUFFICIENT_FREE_DISK_SPACE: VmSnapshotFailureDetails.SnapshotFailureReason
    SNAPSHOT_FAILURE_REASON_VM_KILLED_BUT_EXITED_UNHEALTHY: VmSnapshotFailureDetails.SnapshotFailureReason
    SNAPSHOT_FAILURE_REASON_VM_KILLED_BUT_TIMED_OUT: VmSnapshotFailureDetails.SnapshotFailureReason
    class RestoreSnapshotFailureReason(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        RESTORE_SNAPSHOT_FAILURE_REASON_UNKNOWN: _ClassVar[VmSnapshotFailureDetails.RestoreSnapshotFailureReason]
        RESTORE_SNAPSHOT_FAILURE_REASON_MARKED_INVALID: _ClassVar[VmSnapshotFailureDetails.RestoreSnapshotFailureReason]
        RESTORE_SNAPSHOT_FAILURE_REASON_CLI_ARGS_MISMATCH: _ClassVar[VmSnapshotFailureDetails.RestoreSnapshotFailureReason]
        RESTORE_SNAPSHOT_FAILURE_REASON_STATIC_FLAGS_MISMATCH: _ClassVar[VmSnapshotFailureDetails.RestoreSnapshotFailureReason]
        RESTORE_SNAPSHOT_FAILURE_REASON_PHENOTYPE_FLAGS_MISMATCH: _ClassVar[VmSnapshotFailureDetails.RestoreSnapshotFailureReason]
    RESTORE_SNAPSHOT_FAILURE_REASON_UNKNOWN: VmSnapshotFailureDetails.RestoreSnapshotFailureReason
    RESTORE_SNAPSHOT_FAILURE_REASON_MARKED_INVALID: VmSnapshotFailureDetails.RestoreSnapshotFailureReason
    RESTORE_SNAPSHOT_FAILURE_REASON_CLI_ARGS_MISMATCH: VmSnapshotFailureDetails.RestoreSnapshotFailureReason
    RESTORE_SNAPSHOT_FAILURE_REASON_STATIC_FLAGS_MISMATCH: VmSnapshotFailureDetails.RestoreSnapshotFailureReason
    RESTORE_SNAPSHOT_FAILURE_REASON_PHENOTYPE_FLAGS_MISMATCH: VmSnapshotFailureDetails.RestoreSnapshotFailureReason
    SNAPSHOT_FAILURE_REASONS_FIELD_NUMBER: _ClassVar[int]
    RESTORE_FAILURE_REASONS_FIELD_NUMBER: _ClassVar[int]
    snapshot_failure_reasons: _containers.RepeatedScalarFieldContainer[VmSnapshotFailureDetails.SnapshotFailureReason]
    restore_failure_reasons: _containers.RepeatedScalarFieldContainer[VmSnapshotFailureDetails.RestoreSnapshotFailureReason]
    def __init__(self, snapshot_failure_reasons: _Optional[_Iterable[_Union[VmSnapshotFailureDetails.SnapshotFailureReason, str]]] = ..., restore_failure_reasons: _Optional[_Iterable[_Union[VmSnapshotFailureDetails.RestoreSnapshotFailureReason, str]]] = ...) -> None: ...

class VmSnapshotDetails(_message.Message):
    __slots__ = ("data_size_bytes",)
    DATA_SIZE_BYTES_FIELD_NUMBER: _ClassVar[int]
    data_size_bytes: int
    def __init__(self, data_size_bytes: _Optional[int] = ...) -> None: ...

class ShortcutLifecycleDetails(_message.Message):
    __slots__ = ("location", "trigger", "affected_fields")
    class ShortcutEventTrigger(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        SHORTCUT_EVENT_TRIGGER_UNKNOWN: _ClassVar[ShortcutLifecycleDetails.ShortcutEventTrigger]
        SHORTCUT_EVENT_TRIGGER_AUTO: _ClassVar[ShortcutLifecycleDetails.ShortcutEventTrigger]
        SHORTCUT_EVENT_TRIGGER_USER: _ClassVar[ShortcutLifecycleDetails.ShortcutEventTrigger]
    SHORTCUT_EVENT_TRIGGER_UNKNOWN: ShortcutLifecycleDetails.ShortcutEventTrigger
    SHORTCUT_EVENT_TRIGGER_AUTO: ShortcutLifecycleDetails.ShortcutEventTrigger
    SHORTCUT_EVENT_TRIGGER_USER: ShortcutLifecycleDetails.ShortcutEventTrigger
    class ShortcutField(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        SHORTCUT_FIELD_UNKNOWN: _ClassVar[ShortcutLifecycleDetails.ShortcutField]
        SHORTCUT_FIELD_DESCRIPTION: _ClassVar[ShortcutLifecycleDetails.ShortcutField]
        SHORTCUT_FIELD_PATH_NAME: _ClassVar[ShortcutLifecycleDetails.ShortcutField]
        SHORTCUT_FIELD_ICON_INDEX: _ClassVar[ShortcutLifecycleDetails.ShortcutField]
        SHORTCUT_FIELD_ICON_PATH_NAME: _ClassVar[ShortcutLifecycleDetails.ShortcutField]
        SHORTCUT_FIELD_TARGET: _ClassVar[ShortcutLifecycleDetails.ShortcutField]
        SHORTCUT_FIELD_TARGET_ARGUMENTS: _ClassVar[ShortcutLifecycleDetails.ShortcutField]
    SHORTCUT_FIELD_UNKNOWN: ShortcutLifecycleDetails.ShortcutField
    SHORTCUT_FIELD_DESCRIPTION: ShortcutLifecycleDetails.ShortcutField
    SHORTCUT_FIELD_PATH_NAME: ShortcutLifecycleDetails.ShortcutField
    SHORTCUT_FIELD_ICON_INDEX: ShortcutLifecycleDetails.ShortcutField
    SHORTCUT_FIELD_ICON_PATH_NAME: ShortcutLifecycleDetails.ShortcutField
    SHORTCUT_FIELD_TARGET: ShortcutLifecycleDetails.ShortcutField
    SHORTCUT_FIELD_TARGET_ARGUMENTS: ShortcutLifecycleDetails.ShortcutField
    LOCATION_FIELD_NUMBER: _ClassVar[int]
    TRIGGER_FIELD_NUMBER: _ClassVar[int]
    AFFECTED_FIELDS_FIELD_NUMBER: _ClassVar[int]
    location: ShortcutLocation
    trigger: ShortcutLifecycleDetails.ShortcutEventTrigger
    affected_fields: _containers.RepeatedScalarFieldContainer[ShortcutLifecycleDetails.ShortcutField]
    def __init__(self, location: _Optional[_Union[ShortcutLocation, str]] = ..., trigger: _Optional[_Union[ShortcutLifecycleDetails.ShortcutEventTrigger, str]] = ..., affected_fields: _Optional[_Iterable[_Union[ShortcutLifecycleDetails.ShortcutField, str]]] = ...) -> None: ...

class NexusEligibilityDetails(_message.Message):
    __slots__ = ("is_gpu_supported", "is_driver_compatible", "is_gpu_rdna", "is_odm_cab_present")
    IS_GPU_SUPPORTED_FIELD_NUMBER: _ClassVar[int]
    IS_DRIVER_COMPATIBLE_FIELD_NUMBER: _ClassVar[int]
    IS_GPU_RDNA_FIELD_NUMBER: _ClassVar[int]
    IS_ODM_CAB_PRESENT_FIELD_NUMBER: _ClassVar[int]
    is_gpu_supported: bool
    is_driver_compatible: bool
    is_gpu_rdna: bool
    is_odm_cab_present: bool
    def __init__(self, is_gpu_supported: _Optional[bool] = ..., is_driver_compatible: _Optional[bool] = ..., is_gpu_rdna: _Optional[bool] = ..., is_odm_cab_present: _Optional[bool] = ...) -> None: ...

class BssIdentityDetails(_message.Message):
    __slots__ = ("fingerprint",)
    FINGERPRINT_FIELD_NUMBER: _ClassVar[int]
    fingerprint: str
    def __init__(self, fingerprint: _Optional[str] = ...) -> None: ...

class BssSignInDetails(_message.Message):
    __slots__ = ("is_reauthentication",)
    IS_REAUTHENTICATION_FIELD_NUMBER: _ClassVar[int]
    is_reauthentication: bool
    def __init__(self, is_reauthentication: _Optional[bool] = ...) -> None: ...

class BssAccountsDetails(_message.Message):
    __slots__ = ("num_accounts", "num_onboarded_accounts", "num_authenticated_accounts", "num_external_identity_accounts")
    NUM_ACCOUNTS_FIELD_NUMBER: _ClassVar[int]
    NUM_ONBOARDED_ACCOUNTS_FIELD_NUMBER: _ClassVar[int]
    NUM_AUTHENTICATED_ACCOUNTS_FIELD_NUMBER: _ClassVar[int]
    NUM_EXTERNAL_IDENTITY_ACCOUNTS_FIELD_NUMBER: _ClassVar[int]
    num_accounts: int
    num_onboarded_accounts: int
    num_authenticated_accounts: int
    num_external_identity_accounts: int
    def __init__(self, num_accounts: _Optional[int] = ..., num_onboarded_accounts: _Optional[int] = ..., num_authenticated_accounts: _Optional[int] = ..., num_external_identity_accounts: _Optional[int] = ...) -> None: ...

class HaxmVmMetricsDetails(_message.Message):
    __slots__ = ("perf_ctr", "perf_ctr_freq", "tlb_flush_count", "mem")
    class HaxmMemMetrics(_message.Message):
        __slots__ = ("mapped_pages", "page_mapping_races", "ptwalk_waits")
        MAPPED_PAGES_FIELD_NUMBER: _ClassVar[int]
        PAGE_MAPPING_RACES_FIELD_NUMBER: _ClassVar[int]
        PTWALK_WAITS_FIELD_NUMBER: _ClassVar[int]
        mapped_pages: int
        page_mapping_races: int
        ptwalk_waits: int
        def __init__(self, mapped_pages: _Optional[int] = ..., page_mapping_races: _Optional[int] = ..., ptwalk_waits: _Optional[int] = ...) -> None: ...
    PERF_CTR_FIELD_NUMBER: _ClassVar[int]
    PERF_CTR_FREQ_FIELD_NUMBER: _ClassVar[int]
    TLB_FLUSH_COUNT_FIELD_NUMBER: _ClassVar[int]
    MEM_FIELD_NUMBER: _ClassVar[int]
    perf_ctr: int
    perf_ctr_freq: int
    tlb_flush_count: int
    mem: HaxmVmMetricsDetails.HaxmMemMetrics
    def __init__(self, perf_ctr: _Optional[int] = ..., perf_ctr_freq: _Optional[int] = ..., tlb_flush_count: _Optional[int] = ..., mem: _Optional[_Union[HaxmVmMetricsDetails.HaxmMemMetrics, _Mapping]] = ...) -> None: ...

class HaxmVcpuMetricsDetails(_message.Message):
    __slots__ = ("vcpu_id", "perf_ctr", "perf_ctr_freq", "vmenter_count", "tlb_flush_count", "in_vm_time", "core_switch_count", "virt_enabled_on_entry", "userspace_exits", "exits_by_reason", "npt_nomem_retry", "npt_mmio", "exit_handler_time", "npf_handler_time")
    class ExitsByReasonEntry(_message.Message):
        __slots__ = ("key", "value")
        KEY_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        key: int
        value: int
        def __init__(self, key: _Optional[int] = ..., value: _Optional[int] = ...) -> None: ...
    VCPU_ID_FIELD_NUMBER: _ClassVar[int]
    PERF_CTR_FIELD_NUMBER: _ClassVar[int]
    PERF_CTR_FREQ_FIELD_NUMBER: _ClassVar[int]
    VMENTER_COUNT_FIELD_NUMBER: _ClassVar[int]
    TLB_FLUSH_COUNT_FIELD_NUMBER: _ClassVar[int]
    IN_VM_TIME_FIELD_NUMBER: _ClassVar[int]
    CORE_SWITCH_COUNT_FIELD_NUMBER: _ClassVar[int]
    VIRT_ENABLED_ON_ENTRY_FIELD_NUMBER: _ClassVar[int]
    USERSPACE_EXITS_FIELD_NUMBER: _ClassVar[int]
    EXITS_BY_REASON_FIELD_NUMBER: _ClassVar[int]
    NPT_NOMEM_RETRY_FIELD_NUMBER: _ClassVar[int]
    NPT_MMIO_FIELD_NUMBER: _ClassVar[int]
    EXIT_HANDLER_TIME_FIELD_NUMBER: _ClassVar[int]
    NPF_HANDLER_TIME_FIELD_NUMBER: _ClassVar[int]
    vcpu_id: int
    perf_ctr: int
    perf_ctr_freq: int
    vmenter_count: int
    tlb_flush_count: int
    in_vm_time: int
    core_switch_count: int
    virt_enabled_on_entry: int
    userspace_exits: int
    exits_by_reason: _containers.ScalarMap[int, int]
    npt_nomem_retry: int
    npt_mmio: int
    exit_handler_time: int
    npf_handler_time: int
    def __init__(self, vcpu_id: _Optional[int] = ..., perf_ctr: _Optional[int] = ..., perf_ctr_freq: _Optional[int] = ..., vmenter_count: _Optional[int] = ..., tlb_flush_count: _Optional[int] = ..., in_vm_time: _Optional[int] = ..., core_switch_count: _Optional[int] = ..., virt_enabled_on_entry: _Optional[int] = ..., userspace_exits: _Optional[int] = ..., exits_by_reason: _Optional[_Mapping[int, int]] = ..., npt_nomem_retry: _Optional[int] = ..., npt_mmio: _Optional[int] = ..., exit_handler_time: _Optional[int] = ..., npf_handler_time: _Optional[int] = ...) -> None: ...

class GuestDisplayFailureDetails(_message.Message):
    __slots__ = ("number_of_existing_displays",)
    NUMBER_OF_EXISTING_DISPLAYS_FIELD_NUMBER: _ClassVar[int]
    number_of_existing_displays: int
    def __init__(self, number_of_existing_displays: _Optional[int] = ...) -> None: ...

class FlexMemorySynchronizeDetails(_message.Message):
    __slots__ = ("elapsed_time_ms", "balloon_size_bytes", "host_memory_size_bytes", "guest_memory_size_bytes", "num_allocation_calls", "num_allocated_bytes", "num_free_calls", "num_freed_bytes")
    ELAPSED_TIME_MS_FIELD_NUMBER: _ClassVar[int]
    BALLOON_SIZE_BYTES_FIELD_NUMBER: _ClassVar[int]
    HOST_MEMORY_SIZE_BYTES_FIELD_NUMBER: _ClassVar[int]
    GUEST_MEMORY_SIZE_BYTES_FIELD_NUMBER: _ClassVar[int]
    NUM_ALLOCATION_CALLS_FIELD_NUMBER: _ClassVar[int]
    NUM_ALLOCATED_BYTES_FIELD_NUMBER: _ClassVar[int]
    NUM_FREE_CALLS_FIELD_NUMBER: _ClassVar[int]
    NUM_FREED_BYTES_FIELD_NUMBER: _ClassVar[int]
    elapsed_time_ms: int
    balloon_size_bytes: int
    host_memory_size_bytes: int
    guest_memory_size_bytes: int
    num_allocation_calls: int
    num_allocated_bytes: int
    num_free_calls: int
    num_freed_bytes: int
    def __init__(self, elapsed_time_ms: _Optional[int] = ..., balloon_size_bytes: _Optional[int] = ..., host_memory_size_bytes: _Optional[int] = ..., guest_memory_size_bytes: _Optional[int] = ..., num_allocation_calls: _Optional[int] = ..., num_allocated_bytes: _Optional[int] = ..., num_free_calls: _Optional[int] = ..., num_freed_bytes: _Optional[int] = ...) -> None: ...

class ClientStateDetails(_message.Message):
    __slots__ = ("is_first_time_onboarding", "is_first_time_game_install", "is_first_time_game_launch")
    IS_FIRST_TIME_ONBOARDING_FIELD_NUMBER: _ClassVar[int]
    IS_FIRST_TIME_GAME_INSTALL_FIELD_NUMBER: _ClassVar[int]
    IS_FIRST_TIME_GAME_LAUNCH_FIELD_NUMBER: _ClassVar[int]
    is_first_time_onboarding: bool
    is_first_time_game_install: bool
    is_first_time_game_launch: bool
    def __init__(self, is_first_time_onboarding: _Optional[bool] = ..., is_first_time_game_install: _Optional[bool] = ..., is_first_time_game_launch: _Optional[bool] = ...) -> None: ...

class ProblematicPackageDialogDetails(_message.Message):
    __slots__ = ("outcome",)
    OUTCOME_FIELD_NUMBER: _ClassVar[int]
    outcome: ProblematicPackageDialogOutcome
    def __init__(self, outcome: _Optional[_Union[ProblematicPackageDialogOutcome, str]] = ...) -> None: ...

class GuestDisplayDetails(_message.Message):
    __slots__ = ("display_id",)
    DISPLAY_ID_FIELD_NUMBER: _ClassVar[int]
    display_id: int
    def __init__(self, display_id: _Optional[int] = ...) -> None: ...

class GameReferrerDetails(_message.Message):
    __slots__ = ("referrer",)
    REFERRER_FIELD_NUMBER: _ClassVar[int]
    referrer: str
    def __init__(self, referrer: _Optional[str] = ...) -> None: ...

class NativeCpuInfoDiffDetails(_message.Message):
    __slots__ = ("native_cpu_info", "wmi_cpu_info")
    class CpuInfo(_message.Message):
        __slots__ = ("cpu_manufacturer", "cpu_version", "num_cores", "num_logical_processors", "current_clock_speed_mhz", "max_clock_speed_mhz", "is_virtualization_enabled", "has_second_level_address_translation", "processor_id", "processor_family", "processor_model")
        class CpuManufacturer(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
            __slots__ = ()
            CPU_MANUFACTURER_UNKNOWN: _ClassVar[NativeCpuInfoDiffDetails.CpuInfo.CpuManufacturer]
            CPU_MANUFACTURER_INTEL: _ClassVar[NativeCpuInfoDiffDetails.CpuInfo.CpuManufacturer]
            CPU_MANUFACTURER_AMD: _ClassVar[NativeCpuInfoDiffDetails.CpuInfo.CpuManufacturer]
        CPU_MANUFACTURER_UNKNOWN: NativeCpuInfoDiffDetails.CpuInfo.CpuManufacturer
        CPU_MANUFACTURER_INTEL: NativeCpuInfoDiffDetails.CpuInfo.CpuManufacturer
        CPU_MANUFACTURER_AMD: NativeCpuInfoDiffDetails.CpuInfo.CpuManufacturer
        class TriState(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
            __slots__ = ()
            TRI_STATE_UNKNOWN: _ClassVar[NativeCpuInfoDiffDetails.CpuInfo.TriState]
            TRI_STATE_YES: _ClassVar[NativeCpuInfoDiffDetails.CpuInfo.TriState]
            TRI_STATE_NO: _ClassVar[NativeCpuInfoDiffDetails.CpuInfo.TriState]
        TRI_STATE_UNKNOWN: NativeCpuInfoDiffDetails.CpuInfo.TriState
        TRI_STATE_YES: NativeCpuInfoDiffDetails.CpuInfo.TriState
        TRI_STATE_NO: NativeCpuInfoDiffDetails.CpuInfo.TriState
        CPU_MANUFACTURER_FIELD_NUMBER: _ClassVar[int]
        CPU_VERSION_FIELD_NUMBER: _ClassVar[int]
        NUM_CORES_FIELD_NUMBER: _ClassVar[int]
        NUM_LOGICAL_PROCESSORS_FIELD_NUMBER: _ClassVar[int]
        CURRENT_CLOCK_SPEED_MHZ_FIELD_NUMBER: _ClassVar[int]
        MAX_CLOCK_SPEED_MHZ_FIELD_NUMBER: _ClassVar[int]
        IS_VIRTUALIZATION_ENABLED_FIELD_NUMBER: _ClassVar[int]
        HAS_SECOND_LEVEL_ADDRESS_TRANSLATION_FIELD_NUMBER: _ClassVar[int]
        PROCESSOR_ID_FIELD_NUMBER: _ClassVar[int]
        PROCESSOR_FAMILY_FIELD_NUMBER: _ClassVar[int]
        PROCESSOR_MODEL_FIELD_NUMBER: _ClassVar[int]
        cpu_manufacturer: NativeCpuInfoDiffDetails.CpuInfo.CpuManufacturer
        cpu_version: str
        num_cores: int
        num_logical_processors: int
        current_clock_speed_mhz: int
        max_clock_speed_mhz: int
        is_virtualization_enabled: NativeCpuInfoDiffDetails.CpuInfo.TriState
        has_second_level_address_translation: NativeCpuInfoDiffDetails.CpuInfo.TriState
        processor_id: int
        processor_family: int
        processor_model: int
        def __init__(self, cpu_manufacturer: _Optional[_Union[NativeCpuInfoDiffDetails.CpuInfo.CpuManufacturer, str]] = ..., cpu_version: _Optional[str] = ..., num_cores: _Optional[int] = ..., num_logical_processors: _Optional[int] = ..., current_clock_speed_mhz: _Optional[int] = ..., max_clock_speed_mhz: _Optional[int] = ..., is_virtualization_enabled: _Optional[_Union[NativeCpuInfoDiffDetails.CpuInfo.TriState, str]] = ..., has_second_level_address_translation: _Optional[_Union[NativeCpuInfoDiffDetails.CpuInfo.TriState, str]] = ..., processor_id: _Optional[int] = ..., processor_family: _Optional[int] = ..., processor_model: _Optional[int] = ...) -> None: ...
    NATIVE_CPU_INFO_FIELD_NUMBER: _ClassVar[int]
    WMI_CPU_INFO_FIELD_NUMBER: _ClassVar[int]
    native_cpu_info: NativeCpuInfoDiffDetails.CpuInfo
    wmi_cpu_info: NativeCpuInfoDiffDetails.CpuInfo
    def __init__(self, native_cpu_info: _Optional[_Union[NativeCpuInfoDiffDetails.CpuInfo, _Mapping]] = ..., wmi_cpu_info: _Optional[_Union[NativeCpuInfoDiffDetails.CpuInfo, _Mapping]] = ...) -> None: ...

class NativeDiskInfoDiffDetails(_message.Message):
    __slots__ = ("native_disk_info", "wmi_disk_info")
    class DiskInfo(_message.Message):
        __slots__ = ("name", "media", "bus", "disk_size_bytes", "drive_letters")
        NAME_FIELD_NUMBER: _ClassVar[int]
        MEDIA_FIELD_NUMBER: _ClassVar[int]
        BUS_FIELD_NUMBER: _ClassVar[int]
        DISK_SIZE_BYTES_FIELD_NUMBER: _ClassVar[int]
        DRIVE_LETTERS_FIELD_NUMBER: _ClassVar[int]
        name: str
        media: DiskMediaType
        bus: DiskInterfaceType
        disk_size_bytes: int
        drive_letters: str
        def __init__(self, name: _Optional[str] = ..., media: _Optional[_Union[DiskMediaType, str]] = ..., bus: _Optional[_Union[DiskInterfaceType, str]] = ..., disk_size_bytes: _Optional[int] = ..., drive_letters: _Optional[str] = ...) -> None: ...
    NATIVE_DISK_INFO_FIELD_NUMBER: _ClassVar[int]
    WMI_DISK_INFO_FIELD_NUMBER: _ClassVar[int]
    native_disk_info: _containers.RepeatedCompositeFieldContainer[NativeDiskInfoDiffDetails.DiskInfo]
    wmi_disk_info: _containers.RepeatedCompositeFieldContainer[NativeDiskInfoDiffDetails.DiskInfo]
    def __init__(self, native_disk_info: _Optional[_Iterable[_Union[NativeDiskInfoDiffDetails.DiskInfo, _Mapping]]] = ..., wmi_disk_info: _Optional[_Iterable[_Union[NativeDiskInfoDiffDetails.DiskInfo, _Mapping]]] = ...) -> None: ...

class PurchaseDetails(_message.Message):
    __slots__ = ("purchase_item", "is_points_spend_offer", "is_android_emulator_acquisition")
    class PurchaseItem(_message.Message):
        __slots__ = ("item_id", "item_type")
        ITEM_ID_FIELD_NUMBER: _ClassVar[int]
        ITEM_TYPE_FIELD_NUMBER: _ClassVar[int]
        item_id: str
        item_type: int
        def __init__(self, item_id: _Optional[str] = ..., item_type: _Optional[int] = ...) -> None: ...
    PURCHASE_ITEM_FIELD_NUMBER: _ClassVar[int]
    IS_POINTS_SPEND_OFFER_FIELD_NUMBER: _ClassVar[int]
    IS_ANDROID_EMULATOR_ACQUISITION_FIELD_NUMBER: _ClassVar[int]
    purchase_item: PurchaseDetails.PurchaseItem
    is_points_spend_offer: bool
    is_android_emulator_acquisition: bool
    def __init__(self, purchase_item: _Optional[_Union[PurchaseDetails.PurchaseItem, _Mapping]] = ..., is_points_spend_offer: _Optional[bool] = ..., is_android_emulator_acquisition: _Optional[bool] = ...) -> None: ...

class FeedbackSubmissionDetails(_message.Message):
    __slots__ = ("is_trace_data_attached", "trace_size_in_kb")
    IS_TRACE_DATA_ATTACHED_FIELD_NUMBER: _ClassVar[int]
    TRACE_SIZE_IN_KB_FIELD_NUMBER: _ClassVar[int]
    is_trace_data_attached: bool
    trace_size_in_kb: int
    def __init__(self, is_trace_data_attached: _Optional[bool] = ..., trace_size_in_kb: _Optional[int] = ...) -> None: ...

class SystemComponentDetails(_message.Message):
    __slots__ = ("system_component_type",)
    SYSTEM_COMPONENT_TYPE_FIELD_NUMBER: _ClassVar[int]
    system_component_type: SystemComponentType
    def __init__(self, system_component_type: _Optional[_Union[SystemComponentType, str]] = ...) -> None: ...

class PpmCommandDetails(_message.Message):
    __slots__ = ("command_type", "is_elevated", "download")
    class PpmDownloadInfo(_message.Message):
        __slots__ = ("download_mode",)
        DOWNLOAD_MODE_FIELD_NUMBER: _ClassVar[int]
        download_mode: PpmDownloadMode
        def __init__(self, download_mode: _Optional[_Union[PpmDownloadMode, str]] = ...) -> None: ...
    COMMAND_TYPE_FIELD_NUMBER: _ClassVar[int]
    IS_ELEVATED_FIELD_NUMBER: _ClassVar[int]
    DOWNLOAD_FIELD_NUMBER: _ClassVar[int]
    command_type: PpmCommandType
    is_elevated: bool
    download: PpmCommandDetails.PpmDownloadInfo
    def __init__(self, command_type: _Optional[_Union[PpmCommandType, str]] = ..., is_elevated: _Optional[bool] = ..., download: _Optional[_Union[PpmCommandDetails.PpmDownloadInfo, _Mapping]] = ...) -> None: ...

class PpmErrorDetails(_message.Message):
    __slots__ = ("command_type", "error_reason", "http_error", "installation_integrity_check_error_detail")
    class PpmErrorReason(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        PPM_ERROR_REASON_UNKNOWN: _ClassVar[PpmErrorDetails.PpmErrorReason]
        PPM_ERROR_REASON_ELEVATION_REQUIRED: _ClassVar[PpmErrorDetails.PpmErrorReason]
        PPM_ERROR_REASON_NETWORKING_FAILED: _ClassVar[PpmErrorDetails.PpmErrorReason]
        PPM_ERROR_REASON_DISK_FULL: _ClassVar[PpmErrorDetails.PpmErrorReason]
        PPM_ERROR_REASON_HTTP_FAILED: _ClassVar[PpmErrorDetails.PpmErrorReason]
        PPM_ERROR_REASON_OPERATION_CANCELLED: _ClassVar[PpmErrorDetails.PpmErrorReason]
        PPM_ERROR_REASON_RESUME_DOWNLOAD_FAILED: _ClassVar[PpmErrorDetails.PpmErrorReason]
        PPM_ERROR_REASON_DELTA_PATCHING_FAILED: _ClassVar[PpmErrorDetails.PpmErrorReason]
        PPM_ERROR_REASON_UNOBSERVED_EXCEPTION: _ClassVar[PpmErrorDetails.PpmErrorReason]
        PPM_ERROR_REASON_CRASHPAD_SETUP_FAILED: _ClassVar[PpmErrorDetails.PpmErrorReason]
        PPM_ERROR_REASON_CRC_CHECK_FAILED: _ClassVar[PpmErrorDetails.PpmErrorReason]
        PPM_ERROR_REASON_PROCESS_COMMAND_LINE_ERROR: _ClassVar[PpmErrorDetails.PpmErrorReason]
        PPM_ERROR_REASON_IPC_SETUP_ERROR: _ClassVar[PpmErrorDetails.PpmErrorReason]
        PPM_ERROR_REASON_FILE_NOT_FOUND_ERROR: _ClassVar[PpmErrorDetails.PpmErrorReason]
        PPM_ERROR_REASON_IO_ERROR: _ClassVar[PpmErrorDetails.PpmErrorReason]
        PPM_ERROR_REASON_SECURITY_ERROR: _ClassVar[PpmErrorDetails.PpmErrorReason]
        PPM_ERROR_REASON_SIGNATURE_MISMATCH_ERROR: _ClassVar[PpmErrorDetails.PpmErrorReason]
        PPM_ERROR_REASON_FILE_LOCKED_ERROR: _ClassVar[PpmErrorDetails.PpmErrorReason]
        PPM_ERROR_REASON_ARGUMENT_ERROR: _ClassVar[PpmErrorDetails.PpmErrorReason]
        PPM_ERROR_REASON_INTERNAL_ERROR: _ClassVar[PpmErrorDetails.PpmErrorReason]
        PPM_ERROR_REASON_PATH_TOO_LONG_ERROR: _ClassVar[PpmErrorDetails.PpmErrorReason]
        PPM_ERROR_REASON_INSTALLATION_INTEGRITY_CHECK_ERROR: _ClassVar[PpmErrorDetails.PpmErrorReason]
    PPM_ERROR_REASON_UNKNOWN: PpmErrorDetails.PpmErrorReason
    PPM_ERROR_REASON_ELEVATION_REQUIRED: PpmErrorDetails.PpmErrorReason
    PPM_ERROR_REASON_NETWORKING_FAILED: PpmErrorDetails.PpmErrorReason
    PPM_ERROR_REASON_DISK_FULL: PpmErrorDetails.PpmErrorReason
    PPM_ERROR_REASON_HTTP_FAILED: PpmErrorDetails.PpmErrorReason
    PPM_ERROR_REASON_OPERATION_CANCELLED: PpmErrorDetails.PpmErrorReason
    PPM_ERROR_REASON_RESUME_DOWNLOAD_FAILED: PpmErrorDetails.PpmErrorReason
    PPM_ERROR_REASON_DELTA_PATCHING_FAILED: PpmErrorDetails.PpmErrorReason
    PPM_ERROR_REASON_UNOBSERVED_EXCEPTION: PpmErrorDetails.PpmErrorReason
    PPM_ERROR_REASON_CRASHPAD_SETUP_FAILED: PpmErrorDetails.PpmErrorReason
    PPM_ERROR_REASON_CRC_CHECK_FAILED: PpmErrorDetails.PpmErrorReason
    PPM_ERROR_REASON_PROCESS_COMMAND_LINE_ERROR: PpmErrorDetails.PpmErrorReason
    PPM_ERROR_REASON_IPC_SETUP_ERROR: PpmErrorDetails.PpmErrorReason
    PPM_ERROR_REASON_FILE_NOT_FOUND_ERROR: PpmErrorDetails.PpmErrorReason
    PPM_ERROR_REASON_IO_ERROR: PpmErrorDetails.PpmErrorReason
    PPM_ERROR_REASON_SECURITY_ERROR: PpmErrorDetails.PpmErrorReason
    PPM_ERROR_REASON_SIGNATURE_MISMATCH_ERROR: PpmErrorDetails.PpmErrorReason
    PPM_ERROR_REASON_FILE_LOCKED_ERROR: PpmErrorDetails.PpmErrorReason
    PPM_ERROR_REASON_ARGUMENT_ERROR: PpmErrorDetails.PpmErrorReason
    PPM_ERROR_REASON_INTERNAL_ERROR: PpmErrorDetails.PpmErrorReason
    PPM_ERROR_REASON_PATH_TOO_LONG_ERROR: PpmErrorDetails.PpmErrorReason
    PPM_ERROR_REASON_INSTALLATION_INTEGRITY_CHECK_ERROR: PpmErrorDetails.PpmErrorReason
    class PpmHttpError(_message.Message):
        __slots__ = ("status_code",)
        STATUS_CODE_FIELD_NUMBER: _ClassVar[int]
        status_code: int
        def __init__(self, status_code: _Optional[int] = ...) -> None: ...
    class PpmInstallationIntegrityCheckErrorDetail(_message.Message):
        __slots__ = ("manifest_source",)
        class ManifestSource(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
            __slots__ = ()
            UNKNOWN: _ClassVar[PpmErrorDetails.PpmInstallationIntegrityCheckErrorDetail.ManifestSource]
            INSTALLED_VERSION: _ClassVar[PpmErrorDetails.PpmInstallationIntegrityCheckErrorDetail.ManifestSource]
            UPDATE_VERSION: _ClassVar[PpmErrorDetails.PpmInstallationIntegrityCheckErrorDetail.ManifestSource]
        UNKNOWN: PpmErrorDetails.PpmInstallationIntegrityCheckErrorDetail.ManifestSource
        INSTALLED_VERSION: PpmErrorDetails.PpmInstallationIntegrityCheckErrorDetail.ManifestSource
        UPDATE_VERSION: PpmErrorDetails.PpmInstallationIntegrityCheckErrorDetail.ManifestSource
        MANIFEST_SOURCE_FIELD_NUMBER: _ClassVar[int]
        manifest_source: PpmErrorDetails.PpmInstallationIntegrityCheckErrorDetail.ManifestSource
        def __init__(self, manifest_source: _Optional[_Union[PpmErrorDetails.PpmInstallationIntegrityCheckErrorDetail.ManifestSource, str]] = ...) -> None: ...
    COMMAND_TYPE_FIELD_NUMBER: _ClassVar[int]
    ERROR_REASON_FIELD_NUMBER: _ClassVar[int]
    HTTP_ERROR_FIELD_NUMBER: _ClassVar[int]
    INSTALLATION_INTEGRITY_CHECK_ERROR_DETAIL_FIELD_NUMBER: _ClassVar[int]
    command_type: PpmCommandType
    error_reason: PpmErrorDetails.PpmErrorReason
    http_error: PpmErrorDetails.PpmHttpError
    installation_integrity_check_error_detail: PpmErrorDetails.PpmInstallationIntegrityCheckErrorDetail
    def __init__(self, command_type: _Optional[_Union[PpmCommandType, str]] = ..., error_reason: _Optional[_Union[PpmErrorDetails.PpmErrorReason, str]] = ..., http_error: _Optional[_Union[PpmErrorDetails.PpmHttpError, _Mapping]] = ..., installation_integrity_check_error_detail: _Optional[_Union[PpmErrorDetails.PpmInstallationIntegrityCheckErrorDetail, _Mapping]] = ...) -> None: ...

class PcGameExitDetails(_message.Message):
    __slots__ = ("exit_code",)
    EXIT_CODE_FIELD_NUMBER: _ClassVar[int]
    exit_code: int
    def __init__(self, exit_code: _Optional[int] = ...) -> None: ...

class PmiUpdateDetails(_message.Message):
    __slots__ = ("attempt_number", "reason_for_full_download_attempt")
    ATTEMPT_NUMBER_FIELD_NUMBER: _ClassVar[int]
    REASON_FOR_FULL_DOWNLOAD_ATTEMPT_FIELD_NUMBER: _ClassVar[int]
    attempt_number: int
    reason_for_full_download_attempt: ReasonForFullDownloadAttempt
    def __init__(self, attempt_number: _Optional[int] = ..., reason_for_full_download_attempt: _Optional[_Union[ReasonForFullDownloadAttempt, str]] = ...) -> None: ...

class GatewayRpcErrorDetails(_message.Message):
    __slots__ = ("rpc_error_code", "wpk_delivery_failure_reason")
    RPC_ERROR_CODE_FIELD_NUMBER: _ClassVar[int]
    WPK_DELIVERY_FAILURE_REASON_FIELD_NUMBER: _ClassVar[int]
    rpc_error_code: int
    wpk_delivery_failure_reason: int
    def __init__(self, rpc_error_code: _Optional[int] = ..., wpk_delivery_failure_reason: _Optional[int] = ...) -> None: ...

class GuestDiskDetails(_message.Message):
    __slots__ = ("guest_data_filesystem_type", "guest_data_partition_size_bytes")
    GUEST_DATA_FILESYSTEM_TYPE_FIELD_NUMBER: _ClassVar[int]
    GUEST_DATA_PARTITION_SIZE_BYTES_FIELD_NUMBER: _ClassVar[int]
    guest_data_filesystem_type: GuestFilesystemType
    guest_data_partition_size_bytes: int
    def __init__(self, guest_data_filesystem_type: _Optional[_Union[GuestFilesystemType, str]] = ..., guest_data_partition_size_bytes: _Optional[int] = ...) -> None: ...

class UserdataPreparationDetails(_message.Message):
    __slots__ = ("host_free_space_bytes", "host_total_space_bytes")
    HOST_FREE_SPACE_BYTES_FIELD_NUMBER: _ClassVar[int]
    HOST_TOTAL_SPACE_BYTES_FIELD_NUMBER: _ClassVar[int]
    host_free_space_bytes: int
    host_total_space_bytes: int
    def __init__(self, host_free_space_bytes: _Optional[int] = ..., host_total_space_bytes: _Optional[int] = ...) -> None: ...

class HostDiskSpaceDetails(_message.Message):
    __slots__ = ("host_free_space_bytes", "host_total_space_bytes")
    HOST_FREE_SPACE_BYTES_FIELD_NUMBER: _ClassVar[int]
    HOST_TOTAL_SPACE_BYTES_FIELD_NUMBER: _ClassVar[int]
    host_free_space_bytes: int
    host_total_space_bytes: int
    def __init__(self, host_free_space_bytes: _Optional[int] = ..., host_total_space_bytes: _Optional[int] = ...) -> None: ...

class StartupPathFlagStateDetails(_message.Message):
    __slots__ = ("flag_name", "version", "state")
    FLAG_NAME_FIELD_NUMBER: _ClassVar[int]
    VERSION_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    flag_name: str
    version: int
    state: StartupPathFlagState
    def __init__(self, flag_name: _Optional[str] = ..., version: _Optional[int] = ..., state: _Optional[_Union[StartupPathFlagState, str]] = ...) -> None: ...

class StartupPathAllFlagsDetails(_message.Message):
    __slots__ = ("flags",)
    FLAGS_FIELD_NUMBER: _ClassVar[int]
    flags: _containers.RepeatedCompositeFieldContainer[StartupPathFlagStateDetails]
    def __init__(self, flags: _Optional[_Iterable[_Union[StartupPathFlagStateDetails, _Mapping]]] = ...) -> None: ...

class RecoveryDialogDetails(_message.Message):
    __slots__ = ("dialog_type", "dialog_user_action", "reinstall_context", "secure_env_error_details", "originating_user_action")
    class DialogType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        DIALOG_TYPE_UNKNOWN: _ClassVar[RecoveryDialogDetails.DialogType]
        DIALOG_TYPE_RESTART_ONLY: _ClassVar[RecoveryDialogDetails.DialogType]
        DIALOG_TYPE_RESTART_DEFAULT: _ClassVar[RecoveryDialogDetails.DialogType]
        DIALOG_TYPE_REINSTALL_DEFAULT: _ClassVar[RecoveryDialogDetails.DialogType]
        DIALOG_TYPE_GAME_SELECTION: _ClassVar[RecoveryDialogDetails.DialogType]
        DIALOG_TYPE_REPAIR_AND_DELETE_GAMES_RESTART_DEFAULT: _ClassVar[RecoveryDialogDetails.DialogType]
        DIALOG_TYPE_REPAIR_AND_DELETE_GAMES_DELETE_DEFAULT: _ClassVar[RecoveryDialogDetails.DialogType]
    DIALOG_TYPE_UNKNOWN: RecoveryDialogDetails.DialogType
    DIALOG_TYPE_RESTART_ONLY: RecoveryDialogDetails.DialogType
    DIALOG_TYPE_RESTART_DEFAULT: RecoveryDialogDetails.DialogType
    DIALOG_TYPE_REINSTALL_DEFAULT: RecoveryDialogDetails.DialogType
    DIALOG_TYPE_GAME_SELECTION: RecoveryDialogDetails.DialogType
    DIALOG_TYPE_REPAIR_AND_DELETE_GAMES_RESTART_DEFAULT: RecoveryDialogDetails.DialogType
    DIALOG_TYPE_REPAIR_AND_DELETE_GAMES_DELETE_DEFAULT: RecoveryDialogDetails.DialogType
    class DialogUserAction(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        DIALOG_USER_ACTION_UNKNOWN: _ClassVar[RecoveryDialogDetails.DialogUserAction]
        DIALOG_USER_ACTION_CHOSE_RESTART: _ClassVar[RecoveryDialogDetails.DialogUserAction]
        DIALOG_USER_ACTION_CHOSE_REINSTALL: _ClassVar[RecoveryDialogDetails.DialogUserAction]
        DIALOG_USER_ACTION_CHOSE_GAMES_TO_REINSTALL: _ClassVar[RecoveryDialogDetails.DialogUserAction]
        DIALOG_USER_ACTION_DECLINED: _ClassVar[RecoveryDialogDetails.DialogUserAction]
        DIALOG_USER_ACTION_CHOSE_DELETE_GAMES: _ClassVar[RecoveryDialogDetails.DialogUserAction]
    DIALOG_USER_ACTION_UNKNOWN: RecoveryDialogDetails.DialogUserAction
    DIALOG_USER_ACTION_CHOSE_RESTART: RecoveryDialogDetails.DialogUserAction
    DIALOG_USER_ACTION_CHOSE_REINSTALL: RecoveryDialogDetails.DialogUserAction
    DIALOG_USER_ACTION_CHOSE_GAMES_TO_REINSTALL: RecoveryDialogDetails.DialogUserAction
    DIALOG_USER_ACTION_DECLINED: RecoveryDialogDetails.DialogUserAction
    DIALOG_USER_ACTION_CHOSE_DELETE_GAMES: RecoveryDialogDetails.DialogUserAction
    class OriginatingUserAction(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        ORIGINATING_USER_ACTION_UNKNOWN: _ClassVar[RecoveryDialogDetails.OriginatingUserAction]
        ORIGINATING_USER_ACTION_GAME_INSTALL: _ClassVar[RecoveryDialogDetails.OriginatingUserAction]
        ORIGINATING_USER_ACTION_GAME_UNINSTALL: _ClassVar[RecoveryDialogDetails.OriginatingUserAction]
        ORIGINATING_USER_ACTION_GAME_LAUNCH: _ClassVar[RecoveryDialogDetails.OriginatingUserAction]
        ORIGINATING_USER_ACTION_ACCOUNT_CHANGE: _ClassVar[RecoveryDialogDetails.OriginatingUserAction]
    ORIGINATING_USER_ACTION_UNKNOWN: RecoveryDialogDetails.OriginatingUserAction
    ORIGINATING_USER_ACTION_GAME_INSTALL: RecoveryDialogDetails.OriginatingUserAction
    ORIGINATING_USER_ACTION_GAME_UNINSTALL: RecoveryDialogDetails.OriginatingUserAction
    ORIGINATING_USER_ACTION_GAME_LAUNCH: RecoveryDialogDetails.OriginatingUserAction
    ORIGINATING_USER_ACTION_ACCOUNT_CHANGE: RecoveryDialogDetails.OriginatingUserAction
    class ReinstallContext(_message.Message):
        __slots__ = ("reinstall_game_count",)
        REINSTALL_GAME_COUNT_FIELD_NUMBER: _ClassVar[int]
        reinstall_game_count: int
        def __init__(self, reinstall_game_count: _Optional[int] = ...) -> None: ...
    DIALOG_TYPE_FIELD_NUMBER: _ClassVar[int]
    DIALOG_USER_ACTION_FIELD_NUMBER: _ClassVar[int]
    REINSTALL_CONTEXT_FIELD_NUMBER: _ClassVar[int]
    SECURE_ENV_ERROR_DETAILS_FIELD_NUMBER: _ClassVar[int]
    ORIGINATING_USER_ACTION_FIELD_NUMBER: _ClassVar[int]
    dialog_type: RecoveryDialogDetails.DialogType
    dialog_user_action: RecoveryDialogDetails.DialogUserAction
    reinstall_context: RecoveryDialogDetails.ReinstallContext
    secure_env_error_details: SecureEnvErrorDetails
    originating_user_action: RecoveryDialogDetails.OriginatingUserAction
    def __init__(self, dialog_type: _Optional[_Union[RecoveryDialogDetails.DialogType, str]] = ..., dialog_user_action: _Optional[_Union[RecoveryDialogDetails.DialogUserAction, str]] = ..., reinstall_context: _Optional[_Union[RecoveryDialogDetails.ReinstallContext, _Mapping]] = ..., secure_env_error_details: _Optional[_Union[SecureEnvErrorDetails, _Mapping]] = ..., originating_user_action: _Optional[_Union[RecoveryDialogDetails.OriginatingUserAction, str]] = ...) -> None: ...

class GuestIntentDetails(_message.Message):
    __slots__ = ("intent_action", "resolved_package", "uri_scheme", "uri_host", "was_intercepted")
    class IntentAction(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        ACTION_UNKNOWN: _ClassVar[GuestIntentDetails.IntentAction]
        ACTION_VIEW: _ClassVar[GuestIntentDetails.IntentAction]
        ACTION_SEND: _ClassVar[GuestIntentDetails.IntentAction]
        ACTION_SENDTO: _ClassVar[GuestIntentDetails.IntentAction]
        ACTION_MAIN: _ClassVar[GuestIntentDetails.IntentAction]
        ACTION_OTHER: _ClassVar[GuestIntentDetails.IntentAction]
    ACTION_UNKNOWN: GuestIntentDetails.IntentAction
    ACTION_VIEW: GuestIntentDetails.IntentAction
    ACTION_SEND: GuestIntentDetails.IntentAction
    ACTION_SENDTO: GuestIntentDetails.IntentAction
    ACTION_MAIN: GuestIntentDetails.IntentAction
    ACTION_OTHER: GuestIntentDetails.IntentAction
    class ResolvedPackage(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        PACKAGE_UNKNOWN: _ClassVar[GuestIntentDetails.ResolvedPackage]
        PACKAGE_PLAY_STORE: _ClassVar[GuestIntentDetails.ResolvedPackage]
        PACKAGE_CHROME: _ClassVar[GuestIntentDetails.ResolvedPackage]
        PACKAGE_GMS: _ClassVar[GuestIntentDetails.ResolvedPackage]
        PACKAGE_SETTINGS: _ClassVar[GuestIntentDetails.ResolvedPackage]
        PACKAGE_SYSTEM_BROWSER: _ClassVar[GuestIntentDetails.ResolvedPackage]
        PACKAGE_OTHER_GOOGLE: _ClassVar[GuestIntentDetails.ResolvedPackage]
        PACKAGE_OTHER: _ClassVar[GuestIntentDetails.ResolvedPackage]
    PACKAGE_UNKNOWN: GuestIntentDetails.ResolvedPackage
    PACKAGE_PLAY_STORE: GuestIntentDetails.ResolvedPackage
    PACKAGE_CHROME: GuestIntentDetails.ResolvedPackage
    PACKAGE_GMS: GuestIntentDetails.ResolvedPackage
    PACKAGE_SETTINGS: GuestIntentDetails.ResolvedPackage
    PACKAGE_SYSTEM_BROWSER: GuestIntentDetails.ResolvedPackage
    PACKAGE_OTHER_GOOGLE: GuestIntentDetails.ResolvedPackage
    PACKAGE_OTHER: GuestIntentDetails.ResolvedPackage
    class UriScheme(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        SCHEME_UNKNOWN: _ClassVar[GuestIntentDetails.UriScheme]
        SCHEME_HTTP: _ClassVar[GuestIntentDetails.UriScheme]
        SCHEME_HTTPS: _ClassVar[GuestIntentDetails.UriScheme]
        SCHEME_MARKET: _ClassVar[GuestIntentDetails.UriScheme]
        SCHEME_INTENT: _ClassVar[GuestIntentDetails.UriScheme]
        SCHEME_MAILTO: _ClassVar[GuestIntentDetails.UriScheme]
        SCHEME_FILE: _ClassVar[GuestIntentDetails.UriScheme]
        SCHEME_OTHER: _ClassVar[GuestIntentDetails.UriScheme]
    SCHEME_UNKNOWN: GuestIntentDetails.UriScheme
    SCHEME_HTTP: GuestIntentDetails.UriScheme
    SCHEME_HTTPS: GuestIntentDetails.UriScheme
    SCHEME_MARKET: GuestIntentDetails.UriScheme
    SCHEME_INTENT: GuestIntentDetails.UriScheme
    SCHEME_MAILTO: GuestIntentDetails.UriScheme
    SCHEME_FILE: GuestIntentDetails.UriScheme
    SCHEME_OTHER: GuestIntentDetails.UriScheme
    class UriHost(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        HOST_UNKNOWN: _ClassVar[GuestIntentDetails.UriHost]
        HOST_PLAY_STORE: _ClassVar[GuestIntentDetails.UriHost]
        HOST_GOOGLE_SUPPORT: _ClassVar[GuestIntentDetails.UriHost]
        HOST_GOOGLE_OTHER: _ClassVar[GuestIntentDetails.UriHost]
        HOST_FACEBOOK: _ClassVar[GuestIntentDetails.UriHost]
        HOST_TWITTER: _ClassVar[GuestIntentDetails.UriHost]
        HOST_DISCORD: _ClassVar[GuestIntentDetails.UriHost]
        HOST_OTHER: _ClassVar[GuestIntentDetails.UriHost]
    HOST_UNKNOWN: GuestIntentDetails.UriHost
    HOST_PLAY_STORE: GuestIntentDetails.UriHost
    HOST_GOOGLE_SUPPORT: GuestIntentDetails.UriHost
    HOST_GOOGLE_OTHER: GuestIntentDetails.UriHost
    HOST_FACEBOOK: GuestIntentDetails.UriHost
    HOST_TWITTER: GuestIntentDetails.UriHost
    HOST_DISCORD: GuestIntentDetails.UriHost
    HOST_OTHER: GuestIntentDetails.UriHost
    INTENT_ACTION_FIELD_NUMBER: _ClassVar[int]
    RESOLVED_PACKAGE_FIELD_NUMBER: _ClassVar[int]
    URI_SCHEME_FIELD_NUMBER: _ClassVar[int]
    URI_HOST_FIELD_NUMBER: _ClassVar[int]
    WAS_INTERCEPTED_FIELD_NUMBER: _ClassVar[int]
    intent_action: GuestIntentDetails.IntentAction
    resolved_package: GuestIntentDetails.ResolvedPackage
    uri_scheme: GuestIntentDetails.UriScheme
    uri_host: GuestIntentDetails.UriHost
    was_intercepted: bool
    def __init__(self, intent_action: _Optional[_Union[GuestIntentDetails.IntentAction, str]] = ..., resolved_package: _Optional[_Union[GuestIntentDetails.ResolvedPackage, str]] = ..., uri_scheme: _Optional[_Union[GuestIntentDetails.UriScheme, str]] = ..., uri_host: _Optional[_Union[GuestIntentDetails.UriHost, str]] = ..., was_intercepted: _Optional[bool] = ...) -> None: ...
