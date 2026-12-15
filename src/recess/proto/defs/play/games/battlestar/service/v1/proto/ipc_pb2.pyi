from recess.proto.defs.logs.proto.wireless.android.play.battlestar import battlestar_records_pb2 as _battlestar_records_pb2
from recess.proto.defs.play.games.battlestar.client.v1.proto import local_state_pb2 as _local_state_pb2
from recess.proto.defs.play.games.battlestar.client.v1.proto import notification_settings_pb2 as _notification_settings_pb2
from recess.proto.defs.play.games.battlestar.service.v1.proto import guest_event_pb2 as _guest_event_pb2
from recess.proto.defs.play.games.battlestar.service.v1.proto import security_pb2 as _security_pb2
from recess.proto.defs.play.games.battlestar.shared.v1.proto import dynasty_metadata_pb2 as _dynasty_metadata_pb2
from recess.proto.defs.play.games.battlestar.shared.v1.proto import kiwi_emulator_gui_library_pb2 as _kiwi_emulator_gui_library_pb2
from recess.proto.defs.play.games.battlestar.shared.v1.proto import shared_pb2 as _shared_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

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

class AlsaDeviceType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    ALSA_DEVICE_TYPE_UNKNOWN: _ClassVar[AlsaDeviceType]
    ALSA_DEVICE_TYPE_CAPTURE: _ClassVar[AlsaDeviceType]
    ALSA_DEVICE_TYPE_PLAYBACK: _ClassVar[AlsaDeviceType]

class GuestMode(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    MODE_UNKNOWN: _ClassVar[GuestMode]
    MODE_ACTIVE: _ClassVar[GuestMode]
    MODE_IDLE: _ClassVar[GuestMode]
    MODE_DOZE: _ClassVar[GuestMode]

class TombstoneProtoState(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    STATE_UNKNOWN: _ClassVar[TombstoneProtoState]
    STATE_DISABLED: _ClassVar[TombstoneProtoState]
    STATE_ENABLED: _ClassVar[TombstoneProtoState]
    STATE_ENABLED_WITH_HEADERS: _ClassVar[TombstoneProtoState]

class Platform(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    PLATFORM_UNKNOWN: _ClassVar[Platform]
    PLATFORM_ANDROID: _ClassVar[Platform]
    PLATFORM_PC: _ClassVar[Platform]
    PLATFORM_PC_PMI: _ClassVar[Platform]

class MimeType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    MIME_TYPE_UNKNOWN: _ClassVar[MimeType]
    MIME_TYPE_TEXT: _ClassVar[MimeType]
    MIME_TYPE_IMAGE: _ClassVar[MimeType]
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
ALSA_DEVICE_TYPE_UNKNOWN: AlsaDeviceType
ALSA_DEVICE_TYPE_CAPTURE: AlsaDeviceType
ALSA_DEVICE_TYPE_PLAYBACK: AlsaDeviceType
MODE_UNKNOWN: GuestMode
MODE_ACTIVE: GuestMode
MODE_IDLE: GuestMode
MODE_DOZE: GuestMode
STATE_UNKNOWN: TombstoneProtoState
STATE_DISABLED: TombstoneProtoState
STATE_ENABLED: TombstoneProtoState
STATE_ENABLED_WITH_HEADERS: TombstoneProtoState
PLATFORM_UNKNOWN: Platform
PLATFORM_ANDROID: Platform
PLATFORM_PC: Platform
PLATFORM_PC_PMI: Platform
MIME_TYPE_UNKNOWN: MimeType
MIME_TYPE_TEXT: MimeType
MIME_TYPE_IMAGE: MimeType

class Datagram(_message.Message):
    __slots__ = ("request_id", "response_to", "terminal_response", "launch_game_request", "launch_game_pcs_request", "install_game_request", "set_locale_request", "set_keyboard_layout_request", "sync_local_state_request", "add_account_request", "open_details_page_request", "remove_account_request", "user_state_update", "exit_game_request", "refresh_access_token_request", "uninstall_game_request", "fst_login_request", "pcs_state", "user_settings_state", "change_user_settings_request", "complete_onboarding_request", "user_exit_game_request", "user_exit_game_from_vm_request", "restart_client_request", "kiwi_vm_state", "shutdown_request", "client_navigate_request", "guest_log_events_request", "show_window_request", "set_window_mode_request", "cancel_install_request", "hide_window_request", "set_vm_memory_size_request", "security_trigger", "security_challenge", "security_signal", "guest_events_state", "desktop_client_state", "launch_feedback_request", "set_guest_mode_request", "pcs_system_health_request", "pcs_system_health_report", "launch_advanced_settings_request", "open_post_game_survey_request", "guest_navigate_request", "update_system_time_request", "update_game_request", "confirm_account_switch_request", "reset_purchase_auth_settings_request", "reset_purchase_auth_settings_result", "reset_ad_id_request", "reset_ad_id_result", "set_android_display_request", "suspend_vm_request", "resume_vm_request", "set_mouse_input_mode_request", "launch_oss_license_page_request", "window_settings_state", "set_audio_state_request", "set_overlay_state_request", "foregrounding_permission_request", "set_auth_token_request", "foregrounding_permission_result", "session_invariants_request", "crash_report_request", "configure_hypervisor_request", "kiwi_vm_system_health_request", "kiwi_vm_system_health_report", "gpu_memory_check_result", "collect_mini_bug_report_request", "cancel_mini_bug_report_collection_request", "mini_bug_report_result", "change_volume_control_request", "change_android_resolution_request", "show_about_box_request", "kiwi_vm_process_state", "launch_settings_request", "set_tombstone_proto_state_request", "in_app_purchase_hint_request", "compact_guest_processes_memory_request", "start_trace_request", "stop_trace_request", "create_shortcuts_request", "sleep_vm_request", "snapshot_vm_request", "kill_vm_request", "snapshot_vm_response", "sleep_vm_response", "play_protect_scan_request", "play_protect_scan_result", "allow_foreground_window_request", "android_notification_request", "add_guest_display_request", "add_guest_display_response", "set_continuation_deep_link_request", "android_notification_action", "sync_session_invariants_request", "user_state", "create_android_user_request", "create_android_user_result", "remove_android_user_request", "remove_android_user_result", "map_hwnd_to_display_id_request", "map_hwnd_to_display_id_response", "remove_guest_display_request", "remove_guest_display_response", "update_windows_clipboard_request", "update_android_clipboard_request", "change_notification_settings_request", "update_notification_settings_request", "refresh_windows_notification_setting_request", "kiwi_vm_display_state", "kiwi_vm_audio_states", "sync_global_state_request", "global_state_request", "switch_instance_request", "set_guest_vsync_request", "change_cursor_request", "guest_trace_request", "guest_trace_result", "update_profile_info_request", "update_sidebar_state_request", "process_sidebar_user_action_request", "show_overlay_subpage_request", "clear_android_user_request", "clear_android_user_result", "secure_env_state", "toggle_sidebar_visibility_request", "launch_purchase_request", "update_library_state_request", "process_purchase_completion_request", "guest_use_kiwi_mouse_request", "get_install_location_info_request", "update_install_location_info_request", "set_secure_env_config_request", "sharpening_filter_request", "shared_memory_trace_request", "shared_memory_trace_response", "prepare_purchase_request", "update_developer_mode_request", "start_emulator_install_request", "set_window_theme_request", "file_picker_request", "file_picker_response", "prepare_file_for_android_request", "prepare_file_for_android_response", "pause_install_request", "resume_install_request", "update_developer_mode_response", "empty_response", "unknown_message_response", "stop_trace_response")
    REQUEST_ID_FIELD_NUMBER: _ClassVar[int]
    RESPONSE_TO_FIELD_NUMBER: _ClassVar[int]
    TERMINAL_RESPONSE_FIELD_NUMBER: _ClassVar[int]
    LAUNCH_GAME_REQUEST_FIELD_NUMBER: _ClassVar[int]
    LAUNCH_GAME_PCS_REQUEST_FIELD_NUMBER: _ClassVar[int]
    INSTALL_GAME_REQUEST_FIELD_NUMBER: _ClassVar[int]
    SET_LOCALE_REQUEST_FIELD_NUMBER: _ClassVar[int]
    SET_KEYBOARD_LAYOUT_REQUEST_FIELD_NUMBER: _ClassVar[int]
    SYNC_LOCAL_STATE_REQUEST_FIELD_NUMBER: _ClassVar[int]
    ADD_ACCOUNT_REQUEST_FIELD_NUMBER: _ClassVar[int]
    OPEN_DETAILS_PAGE_REQUEST_FIELD_NUMBER: _ClassVar[int]
    REMOVE_ACCOUNT_REQUEST_FIELD_NUMBER: _ClassVar[int]
    USER_STATE_UPDATE_FIELD_NUMBER: _ClassVar[int]
    EXIT_GAME_REQUEST_FIELD_NUMBER: _ClassVar[int]
    REFRESH_ACCESS_TOKEN_REQUEST_FIELD_NUMBER: _ClassVar[int]
    UNINSTALL_GAME_REQUEST_FIELD_NUMBER: _ClassVar[int]
    FST_LOGIN_REQUEST_FIELD_NUMBER: _ClassVar[int]
    PCS_STATE_FIELD_NUMBER: _ClassVar[int]
    USER_SETTINGS_STATE_FIELD_NUMBER: _ClassVar[int]
    CHANGE_USER_SETTINGS_REQUEST_FIELD_NUMBER: _ClassVar[int]
    COMPLETE_ONBOARDING_REQUEST_FIELD_NUMBER: _ClassVar[int]
    USER_EXIT_GAME_REQUEST_FIELD_NUMBER: _ClassVar[int]
    USER_EXIT_GAME_FROM_VM_REQUEST_FIELD_NUMBER: _ClassVar[int]
    RESTART_CLIENT_REQUEST_FIELD_NUMBER: _ClassVar[int]
    KIWI_VM_STATE_FIELD_NUMBER: _ClassVar[int]
    SHUTDOWN_REQUEST_FIELD_NUMBER: _ClassVar[int]
    CLIENT_NAVIGATE_REQUEST_FIELD_NUMBER: _ClassVar[int]
    GUEST_LOG_EVENTS_REQUEST_FIELD_NUMBER: _ClassVar[int]
    SHOW_WINDOW_REQUEST_FIELD_NUMBER: _ClassVar[int]
    SET_WINDOW_MODE_REQUEST_FIELD_NUMBER: _ClassVar[int]
    CANCEL_INSTALL_REQUEST_FIELD_NUMBER: _ClassVar[int]
    HIDE_WINDOW_REQUEST_FIELD_NUMBER: _ClassVar[int]
    SET_VM_MEMORY_SIZE_REQUEST_FIELD_NUMBER: _ClassVar[int]
    SECURITY_TRIGGER_FIELD_NUMBER: _ClassVar[int]
    SECURITY_CHALLENGE_FIELD_NUMBER: _ClassVar[int]
    SECURITY_SIGNAL_FIELD_NUMBER: _ClassVar[int]
    GUEST_EVENTS_STATE_FIELD_NUMBER: _ClassVar[int]
    DESKTOP_CLIENT_STATE_FIELD_NUMBER: _ClassVar[int]
    LAUNCH_FEEDBACK_REQUEST_FIELD_NUMBER: _ClassVar[int]
    SET_GUEST_MODE_REQUEST_FIELD_NUMBER: _ClassVar[int]
    PCS_SYSTEM_HEALTH_REQUEST_FIELD_NUMBER: _ClassVar[int]
    PCS_SYSTEM_HEALTH_REPORT_FIELD_NUMBER: _ClassVar[int]
    LAUNCH_ADVANCED_SETTINGS_REQUEST_FIELD_NUMBER: _ClassVar[int]
    OPEN_POST_GAME_SURVEY_REQUEST_FIELD_NUMBER: _ClassVar[int]
    GUEST_NAVIGATE_REQUEST_FIELD_NUMBER: _ClassVar[int]
    UPDATE_SYSTEM_TIME_REQUEST_FIELD_NUMBER: _ClassVar[int]
    UPDATE_GAME_REQUEST_FIELD_NUMBER: _ClassVar[int]
    CONFIRM_ACCOUNT_SWITCH_REQUEST_FIELD_NUMBER: _ClassVar[int]
    RESET_PURCHASE_AUTH_SETTINGS_REQUEST_FIELD_NUMBER: _ClassVar[int]
    RESET_PURCHASE_AUTH_SETTINGS_RESULT_FIELD_NUMBER: _ClassVar[int]
    RESET_AD_ID_REQUEST_FIELD_NUMBER: _ClassVar[int]
    RESET_AD_ID_RESULT_FIELD_NUMBER: _ClassVar[int]
    SET_ANDROID_DISPLAY_REQUEST_FIELD_NUMBER: _ClassVar[int]
    SUSPEND_VM_REQUEST_FIELD_NUMBER: _ClassVar[int]
    RESUME_VM_REQUEST_FIELD_NUMBER: _ClassVar[int]
    SET_MOUSE_INPUT_MODE_REQUEST_FIELD_NUMBER: _ClassVar[int]
    LAUNCH_OSS_LICENSE_PAGE_REQUEST_FIELD_NUMBER: _ClassVar[int]
    WINDOW_SETTINGS_STATE_FIELD_NUMBER: _ClassVar[int]
    SET_AUDIO_STATE_REQUEST_FIELD_NUMBER: _ClassVar[int]
    SET_OVERLAY_STATE_REQUEST_FIELD_NUMBER: _ClassVar[int]
    FOREGROUNDING_PERMISSION_REQUEST_FIELD_NUMBER: _ClassVar[int]
    SET_AUTH_TOKEN_REQUEST_FIELD_NUMBER: _ClassVar[int]
    FOREGROUNDING_PERMISSION_RESULT_FIELD_NUMBER: _ClassVar[int]
    SESSION_INVARIANTS_REQUEST_FIELD_NUMBER: _ClassVar[int]
    CRASH_REPORT_REQUEST_FIELD_NUMBER: _ClassVar[int]
    CONFIGURE_HYPERVISOR_REQUEST_FIELD_NUMBER: _ClassVar[int]
    KIWI_VM_SYSTEM_HEALTH_REQUEST_FIELD_NUMBER: _ClassVar[int]
    KIWI_VM_SYSTEM_HEALTH_REPORT_FIELD_NUMBER: _ClassVar[int]
    GPU_MEMORY_CHECK_RESULT_FIELD_NUMBER: _ClassVar[int]
    COLLECT_MINI_BUG_REPORT_REQUEST_FIELD_NUMBER: _ClassVar[int]
    CANCEL_MINI_BUG_REPORT_COLLECTION_REQUEST_FIELD_NUMBER: _ClassVar[int]
    MINI_BUG_REPORT_RESULT_FIELD_NUMBER: _ClassVar[int]
    CHANGE_VOLUME_CONTROL_REQUEST_FIELD_NUMBER: _ClassVar[int]
    CHANGE_ANDROID_RESOLUTION_REQUEST_FIELD_NUMBER: _ClassVar[int]
    SHOW_ABOUT_BOX_REQUEST_FIELD_NUMBER: _ClassVar[int]
    KIWI_VM_PROCESS_STATE_FIELD_NUMBER: _ClassVar[int]
    LAUNCH_SETTINGS_REQUEST_FIELD_NUMBER: _ClassVar[int]
    SET_TOMBSTONE_PROTO_STATE_REQUEST_FIELD_NUMBER: _ClassVar[int]
    IN_APP_PURCHASE_HINT_REQUEST_FIELD_NUMBER: _ClassVar[int]
    COMPACT_GUEST_PROCESSES_MEMORY_REQUEST_FIELD_NUMBER: _ClassVar[int]
    START_TRACE_REQUEST_FIELD_NUMBER: _ClassVar[int]
    STOP_TRACE_REQUEST_FIELD_NUMBER: _ClassVar[int]
    CREATE_SHORTCUTS_REQUEST_FIELD_NUMBER: _ClassVar[int]
    SLEEP_VM_REQUEST_FIELD_NUMBER: _ClassVar[int]
    SNAPSHOT_VM_REQUEST_FIELD_NUMBER: _ClassVar[int]
    KILL_VM_REQUEST_FIELD_NUMBER: _ClassVar[int]
    SNAPSHOT_VM_RESPONSE_FIELD_NUMBER: _ClassVar[int]
    SLEEP_VM_RESPONSE_FIELD_NUMBER: _ClassVar[int]
    PLAY_PROTECT_SCAN_REQUEST_FIELD_NUMBER: _ClassVar[int]
    PLAY_PROTECT_SCAN_RESULT_FIELD_NUMBER: _ClassVar[int]
    ALLOW_FOREGROUND_WINDOW_REQUEST_FIELD_NUMBER: _ClassVar[int]
    ANDROID_NOTIFICATION_REQUEST_FIELD_NUMBER: _ClassVar[int]
    ADD_GUEST_DISPLAY_REQUEST_FIELD_NUMBER: _ClassVar[int]
    ADD_GUEST_DISPLAY_RESPONSE_FIELD_NUMBER: _ClassVar[int]
    SET_CONTINUATION_DEEP_LINK_REQUEST_FIELD_NUMBER: _ClassVar[int]
    ANDROID_NOTIFICATION_ACTION_FIELD_NUMBER: _ClassVar[int]
    SYNC_SESSION_INVARIANTS_REQUEST_FIELD_NUMBER: _ClassVar[int]
    USER_STATE_FIELD_NUMBER: _ClassVar[int]
    CREATE_ANDROID_USER_REQUEST_FIELD_NUMBER: _ClassVar[int]
    CREATE_ANDROID_USER_RESULT_FIELD_NUMBER: _ClassVar[int]
    REMOVE_ANDROID_USER_REQUEST_FIELD_NUMBER: _ClassVar[int]
    REMOVE_ANDROID_USER_RESULT_FIELD_NUMBER: _ClassVar[int]
    MAP_HWND_TO_DISPLAY_ID_REQUEST_FIELD_NUMBER: _ClassVar[int]
    MAP_HWND_TO_DISPLAY_ID_RESPONSE_FIELD_NUMBER: _ClassVar[int]
    REMOVE_GUEST_DISPLAY_REQUEST_FIELD_NUMBER: _ClassVar[int]
    REMOVE_GUEST_DISPLAY_RESPONSE_FIELD_NUMBER: _ClassVar[int]
    UPDATE_WINDOWS_CLIPBOARD_REQUEST_FIELD_NUMBER: _ClassVar[int]
    UPDATE_ANDROID_CLIPBOARD_REQUEST_FIELD_NUMBER: _ClassVar[int]
    CHANGE_NOTIFICATION_SETTINGS_REQUEST_FIELD_NUMBER: _ClassVar[int]
    UPDATE_NOTIFICATION_SETTINGS_REQUEST_FIELD_NUMBER: _ClassVar[int]
    REFRESH_WINDOWS_NOTIFICATION_SETTING_REQUEST_FIELD_NUMBER: _ClassVar[int]
    KIWI_VM_DISPLAY_STATE_FIELD_NUMBER: _ClassVar[int]
    KIWI_VM_AUDIO_STATES_FIELD_NUMBER: _ClassVar[int]
    SYNC_GLOBAL_STATE_REQUEST_FIELD_NUMBER: _ClassVar[int]
    GLOBAL_STATE_REQUEST_FIELD_NUMBER: _ClassVar[int]
    SWITCH_INSTANCE_REQUEST_FIELD_NUMBER: _ClassVar[int]
    SET_GUEST_VSYNC_REQUEST_FIELD_NUMBER: _ClassVar[int]
    CHANGE_CURSOR_REQUEST_FIELD_NUMBER: _ClassVar[int]
    GUEST_TRACE_REQUEST_FIELD_NUMBER: _ClassVar[int]
    GUEST_TRACE_RESULT_FIELD_NUMBER: _ClassVar[int]
    UPDATE_PROFILE_INFO_REQUEST_FIELD_NUMBER: _ClassVar[int]
    UPDATE_SIDEBAR_STATE_REQUEST_FIELD_NUMBER: _ClassVar[int]
    PROCESS_SIDEBAR_USER_ACTION_REQUEST_FIELD_NUMBER: _ClassVar[int]
    SHOW_OVERLAY_SUBPAGE_REQUEST_FIELD_NUMBER: _ClassVar[int]
    CLEAR_ANDROID_USER_REQUEST_FIELD_NUMBER: _ClassVar[int]
    CLEAR_ANDROID_USER_RESULT_FIELD_NUMBER: _ClassVar[int]
    SECURE_ENV_STATE_FIELD_NUMBER: _ClassVar[int]
    TOGGLE_SIDEBAR_VISIBILITY_REQUEST_FIELD_NUMBER: _ClassVar[int]
    LAUNCH_PURCHASE_REQUEST_FIELD_NUMBER: _ClassVar[int]
    UPDATE_LIBRARY_STATE_REQUEST_FIELD_NUMBER: _ClassVar[int]
    PROCESS_PURCHASE_COMPLETION_REQUEST_FIELD_NUMBER: _ClassVar[int]
    GUEST_USE_KIWI_MOUSE_REQUEST_FIELD_NUMBER: _ClassVar[int]
    GET_INSTALL_LOCATION_INFO_REQUEST_FIELD_NUMBER: _ClassVar[int]
    UPDATE_INSTALL_LOCATION_INFO_REQUEST_FIELD_NUMBER: _ClassVar[int]
    SET_SECURE_ENV_CONFIG_REQUEST_FIELD_NUMBER: _ClassVar[int]
    SHARPENING_FILTER_REQUEST_FIELD_NUMBER: _ClassVar[int]
    SHARED_MEMORY_TRACE_REQUEST_FIELD_NUMBER: _ClassVar[int]
    SHARED_MEMORY_TRACE_RESPONSE_FIELD_NUMBER: _ClassVar[int]
    PREPARE_PURCHASE_REQUEST_FIELD_NUMBER: _ClassVar[int]
    UPDATE_DEVELOPER_MODE_REQUEST_FIELD_NUMBER: _ClassVar[int]
    START_EMULATOR_INSTALL_REQUEST_FIELD_NUMBER: _ClassVar[int]
    SET_WINDOW_THEME_REQUEST_FIELD_NUMBER: _ClassVar[int]
    FILE_PICKER_REQUEST_FIELD_NUMBER: _ClassVar[int]
    FILE_PICKER_RESPONSE_FIELD_NUMBER: _ClassVar[int]
    PREPARE_FILE_FOR_ANDROID_REQUEST_FIELD_NUMBER: _ClassVar[int]
    PREPARE_FILE_FOR_ANDROID_RESPONSE_FIELD_NUMBER: _ClassVar[int]
    PAUSE_INSTALL_REQUEST_FIELD_NUMBER: _ClassVar[int]
    RESUME_INSTALL_REQUEST_FIELD_NUMBER: _ClassVar[int]
    UPDATE_DEVELOPER_MODE_RESPONSE_FIELD_NUMBER: _ClassVar[int]
    EMPTY_RESPONSE_FIELD_NUMBER: _ClassVar[int]
    UNKNOWN_MESSAGE_RESPONSE_FIELD_NUMBER: _ClassVar[int]
    STOP_TRACE_RESPONSE_FIELD_NUMBER: _ClassVar[int]
    request_id: str
    response_to: str
    terminal_response: bool
    launch_game_request: LaunchGameRequest
    launch_game_pcs_request: LaunchGamePcsRequest
    install_game_request: InstallGameRequest
    set_locale_request: SetLocaleRequest
    set_keyboard_layout_request: SetKeyboardLayoutRequest
    sync_local_state_request: SyncLocalStateRequest
    add_account_request: AddAccountRequest
    open_details_page_request: OpenDetailsPageRequest
    remove_account_request: RemoveAccountRequest
    user_state_update: UserStateUpdate
    exit_game_request: ExitGameRequest
    refresh_access_token_request: RefreshAccessTokenRequest
    uninstall_game_request: UninstallGameRequest
    fst_login_request: FstLoginRequest
    pcs_state: PlayClientServiceState
    user_settings_state: _shared_pb2.UserSettingsState
    change_user_settings_request: _shared_pb2.ChangeUserSettingsRequest
    complete_onboarding_request: CompleteOnboardingRequest
    user_exit_game_request: UserExitGameRequest
    user_exit_game_from_vm_request: UserExitGameFromVmRequest
    restart_client_request: RestartClientRequest
    kiwi_vm_state: KiwiVmState
    shutdown_request: ShutdownRequest
    client_navigate_request: ClientNavigateRequest
    guest_log_events_request: GuestLogEventsRequest
    show_window_request: ShowWindowRequest
    set_window_mode_request: SetWindowModeRequest
    cancel_install_request: CancelInstallRequest
    hide_window_request: HideWindowRequest
    set_vm_memory_size_request: SetVmMemorySizeRequest
    security_trigger: SecurityTrigger
    security_challenge: _security_pb2.SecurityChallenge
    security_signal: _security_pb2.SecuritySignal
    guest_events_state: GuestEventsState
    desktop_client_state: DesktopClientState
    launch_feedback_request: LaunchFeedbackRequest
    set_guest_mode_request: SetGuestModeRequest
    pcs_system_health_request: PcsSystemHealthRequest
    pcs_system_health_report: PcsSystemHealthReport
    launch_advanced_settings_request: LaunchAdvancedSettingsRequest
    open_post_game_survey_request: OpenPostGameSurveyRequest
    guest_navigate_request: GuestNavigateRequest
    update_system_time_request: UpdateSystemTimeRequest
    update_game_request: UpdateGameRequest
    confirm_account_switch_request: ConfirmAccountSwitchRequest
    reset_purchase_auth_settings_request: ResetPurchaseAuthSettingsRequest
    reset_purchase_auth_settings_result: ResetPurchaseAuthSettingsResult
    reset_ad_id_request: ResetAdIdRequest
    reset_ad_id_result: ResetAdIdResult
    set_android_display_request: SetAndroidDisplayRequest
    suspend_vm_request: SuspendVmRequest
    resume_vm_request: ResumeVmRequest
    set_mouse_input_mode_request: SetMouseInputModeRequest
    launch_oss_license_page_request: LaunchOssLicensePageRequest
    window_settings_state: WindowSettingsState
    set_audio_state_request: SetAudioStateRequest
    set_overlay_state_request: SetOverlayStateRequest
    foregrounding_permission_request: ForegroundingPermissionRequest
    set_auth_token_request: SetAuthTokenRequest
    foregrounding_permission_result: ForegroundingPermissionResult
    session_invariants_request: SessionInvariantsRequest
    crash_report_request: CrashReportRequest
    configure_hypervisor_request: ConfigureHypervisorRequest
    kiwi_vm_system_health_request: KiwiVmSystemHealthRequest
    kiwi_vm_system_health_report: KiwiVmSystemHealthReport
    gpu_memory_check_result: GpuMemoryCheckResult
    collect_mini_bug_report_request: CollectMiniBugReportRequest
    cancel_mini_bug_report_collection_request: CancelMiniBugReportCollectionRequest
    mini_bug_report_result: MiniBugReportResult
    change_volume_control_request: ChangeVolumeControlRequest
    change_android_resolution_request: ChangeAndroidResolutionRequest
    show_about_box_request: ShowAboutBoxRequest
    kiwi_vm_process_state: KiwiVmProcessState
    launch_settings_request: LaunchSettingsRequest
    set_tombstone_proto_state_request: SetTombstoneProtoStateRequest
    in_app_purchase_hint_request: InAppPurchaseHintRequest
    compact_guest_processes_memory_request: CompactGuestProcessesMemoryRequest
    start_trace_request: StartTraceRequest
    stop_trace_request: StopTraceRequest
    create_shortcuts_request: CreateShortcutsRequest
    sleep_vm_request: SleepVmRequest
    snapshot_vm_request: SnapshotVmRequest
    kill_vm_request: KillVmRequest
    snapshot_vm_response: SnapshotVmResponse
    sleep_vm_response: SleepVmResponse
    play_protect_scan_request: PlayProtectScanRequest
    play_protect_scan_result: PlayProtectScanResult
    allow_foreground_window_request: AllowForegroundWindowRequest
    android_notification_request: AndroidNotificationRequest
    add_guest_display_request: AddGuestDisplayRequest
    add_guest_display_response: AddGuestDisplayResponse
    set_continuation_deep_link_request: SetContinuationDeepLinkRequest
    android_notification_action: AndroidNotificationAction
    sync_session_invariants_request: SyncSessionInvariantsRequest
    user_state: AndroidUserState
    create_android_user_request: CreateAndroidUserRequest
    create_android_user_result: CreateAndroidUserResult
    remove_android_user_request: RemoveAndroidUserRequest
    remove_android_user_result: RemoveAndroidUserResult
    map_hwnd_to_display_id_request: MapHwndToDisplayIdRequest
    map_hwnd_to_display_id_response: MapHwndToDisplayIdResponse
    remove_guest_display_request: RemoveGuestDisplayRequest
    remove_guest_display_response: RemoveGuestDisplayResponse
    update_windows_clipboard_request: UpdateWindowsClipboardRequest
    update_android_clipboard_request: UpdateAndroidClipboardRequest
    change_notification_settings_request: ChangeNotificationSettingsRequest
    update_notification_settings_request: UpdateNotificationSettingsRequest
    refresh_windows_notification_setting_request: RefreshWindowsNotificationSettingRequest
    kiwi_vm_display_state: KiwiVmDisplayState
    kiwi_vm_audio_states: KiwiVmAudioStates
    sync_global_state_request: SyncGlobalStateRequest
    global_state_request: GlobalStateRequest
    switch_instance_request: SwitchInstanceRequest
    set_guest_vsync_request: SetGuestVsyncRequest
    change_cursor_request: ChangeCursorRequest
    guest_trace_request: GuestTraceRequest
    guest_trace_result: GuestTraceResult
    update_profile_info_request: UpdateProfileInfoRequest
    update_sidebar_state_request: UpdateSidebarStateRequest
    process_sidebar_user_action_request: ProcessSidebarUserActionRequest
    show_overlay_subpage_request: ShowOverlaySubpageRequest
    clear_android_user_request: ClearAndroidUserRequest
    clear_android_user_result: ClearAndroidUserResult
    secure_env_state: SecureEnvState
    toggle_sidebar_visibility_request: ToggleSidebarVisibilityRequest
    launch_purchase_request: LaunchPurchaseRequest
    update_library_state_request: UpdateLibraryStateRequest
    process_purchase_completion_request: ProcessPurchaseCompletionRequest
    guest_use_kiwi_mouse_request: GuestUseKiwiMouseRequest
    get_install_location_info_request: GetInstallLocationInfoRequest
    update_install_location_info_request: UpdateInstallLocationInfoRequest
    set_secure_env_config_request: SetSecureEnvConfigRequest
    sharpening_filter_request: SharpeningFilterRequest
    shared_memory_trace_request: SharedMemoryTraceRequest
    shared_memory_trace_response: SharedMemoryTraceResponse
    prepare_purchase_request: PreparePurchaseRequest
    update_developer_mode_request: UpdateDeveloperModeRequest
    start_emulator_install_request: StartEmulatorInstallRequest
    set_window_theme_request: SetWindowThemeRequest
    file_picker_request: FilePickerRequest
    file_picker_response: FilePickerResponse
    prepare_file_for_android_request: PrepareFileForAndroidRequest
    prepare_file_for_android_response: PrepareFileForAndroidResponse
    pause_install_request: PauseInstallRequest
    resume_install_request: ResumeInstallRequest
    update_developer_mode_response: UpdateDeveloperModeResponse
    empty_response: EmptyResponse
    unknown_message_response: UnknownMessageResponse
    stop_trace_response: StopTraceResponse
    def __init__(self, request_id: _Optional[str] = ..., response_to: _Optional[str] = ..., terminal_response: _Optional[bool] = ..., launch_game_request: _Optional[_Union[LaunchGameRequest, _Mapping]] = ..., launch_game_pcs_request: _Optional[_Union[LaunchGamePcsRequest, _Mapping]] = ..., install_game_request: _Optional[_Union[InstallGameRequest, _Mapping]] = ..., set_locale_request: _Optional[_Union[SetLocaleRequest, _Mapping]] = ..., set_keyboard_layout_request: _Optional[_Union[SetKeyboardLayoutRequest, _Mapping]] = ..., sync_local_state_request: _Optional[_Union[SyncLocalStateRequest, _Mapping]] = ..., add_account_request: _Optional[_Union[AddAccountRequest, _Mapping]] = ..., open_details_page_request: _Optional[_Union[OpenDetailsPageRequest, _Mapping]] = ..., remove_account_request: _Optional[_Union[RemoveAccountRequest, _Mapping]] = ..., user_state_update: _Optional[_Union[UserStateUpdate, _Mapping]] = ..., exit_game_request: _Optional[_Union[ExitGameRequest, _Mapping]] = ..., refresh_access_token_request: _Optional[_Union[RefreshAccessTokenRequest, _Mapping]] = ..., uninstall_game_request: _Optional[_Union[UninstallGameRequest, _Mapping]] = ..., fst_login_request: _Optional[_Union[FstLoginRequest, _Mapping]] = ..., pcs_state: _Optional[_Union[PlayClientServiceState, _Mapping]] = ..., user_settings_state: _Optional[_Union[_shared_pb2.UserSettingsState, _Mapping]] = ..., change_user_settings_request: _Optional[_Union[_shared_pb2.ChangeUserSettingsRequest, _Mapping]] = ..., complete_onboarding_request: _Optional[_Union[CompleteOnboardingRequest, _Mapping]] = ..., user_exit_game_request: _Optional[_Union[UserExitGameRequest, _Mapping]] = ..., user_exit_game_from_vm_request: _Optional[_Union[UserExitGameFromVmRequest, _Mapping]] = ..., restart_client_request: _Optional[_Union[RestartClientRequest, _Mapping]] = ..., kiwi_vm_state: _Optional[_Union[KiwiVmState, _Mapping]] = ..., shutdown_request: _Optional[_Union[ShutdownRequest, _Mapping]] = ..., client_navigate_request: _Optional[_Union[ClientNavigateRequest, _Mapping]] = ..., guest_log_events_request: _Optional[_Union[GuestLogEventsRequest, _Mapping]] = ..., show_window_request: _Optional[_Union[ShowWindowRequest, _Mapping]] = ..., set_window_mode_request: _Optional[_Union[SetWindowModeRequest, _Mapping]] = ..., cancel_install_request: _Optional[_Union[CancelInstallRequest, _Mapping]] = ..., hide_window_request: _Optional[_Union[HideWindowRequest, _Mapping]] = ..., set_vm_memory_size_request: _Optional[_Union[SetVmMemorySizeRequest, _Mapping]] = ..., security_trigger: _Optional[_Union[SecurityTrigger, _Mapping]] = ..., security_challenge: _Optional[_Union[_security_pb2.SecurityChallenge, _Mapping]] = ..., security_signal: _Optional[_Union[_security_pb2.SecuritySignal, _Mapping]] = ..., guest_events_state: _Optional[_Union[GuestEventsState, _Mapping]] = ..., desktop_client_state: _Optional[_Union[DesktopClientState, _Mapping]] = ..., launch_feedback_request: _Optional[_Union[LaunchFeedbackRequest, _Mapping]] = ..., set_guest_mode_request: _Optional[_Union[SetGuestModeRequest, _Mapping]] = ..., pcs_system_health_request: _Optional[_Union[PcsSystemHealthRequest, _Mapping]] = ..., pcs_system_health_report: _Optional[_Union[PcsSystemHealthReport, _Mapping]] = ..., launch_advanced_settings_request: _Optional[_Union[LaunchAdvancedSettingsRequest, _Mapping]] = ..., open_post_game_survey_request: _Optional[_Union[OpenPostGameSurveyRequest, _Mapping]] = ..., guest_navigate_request: _Optional[_Union[GuestNavigateRequest, _Mapping]] = ..., update_system_time_request: _Optional[_Union[UpdateSystemTimeRequest, _Mapping]] = ..., update_game_request: _Optional[_Union[UpdateGameRequest, _Mapping]] = ..., confirm_account_switch_request: _Optional[_Union[ConfirmAccountSwitchRequest, _Mapping]] = ..., reset_purchase_auth_settings_request: _Optional[_Union[ResetPurchaseAuthSettingsRequest, _Mapping]] = ..., reset_purchase_auth_settings_result: _Optional[_Union[ResetPurchaseAuthSettingsResult, _Mapping]] = ..., reset_ad_id_request: _Optional[_Union[ResetAdIdRequest, _Mapping]] = ..., reset_ad_id_result: _Optional[_Union[ResetAdIdResult, _Mapping]] = ..., set_android_display_request: _Optional[_Union[SetAndroidDisplayRequest, _Mapping]] = ..., suspend_vm_request: _Optional[_Union[SuspendVmRequest, _Mapping]] = ..., resume_vm_request: _Optional[_Union[ResumeVmRequest, _Mapping]] = ..., set_mouse_input_mode_request: _Optional[_Union[SetMouseInputModeRequest, _Mapping]] = ..., launch_oss_license_page_request: _Optional[_Union[LaunchOssLicensePageRequest, _Mapping]] = ..., window_settings_state: _Optional[_Union[WindowSettingsState, _Mapping]] = ..., set_audio_state_request: _Optional[_Union[SetAudioStateRequest, _Mapping]] = ..., set_overlay_state_request: _Optional[_Union[SetOverlayStateRequest, _Mapping]] = ..., foregrounding_permission_request: _Optional[_Union[ForegroundingPermissionRequest, _Mapping]] = ..., set_auth_token_request: _Optional[_Union[SetAuthTokenRequest, _Mapping]] = ..., foregrounding_permission_result: _Optional[_Union[ForegroundingPermissionResult, _Mapping]] = ..., session_invariants_request: _Optional[_Union[SessionInvariantsRequest, _Mapping]] = ..., crash_report_request: _Optional[_Union[CrashReportRequest, _Mapping]] = ..., configure_hypervisor_request: _Optional[_Union[ConfigureHypervisorRequest, _Mapping]] = ..., kiwi_vm_system_health_request: _Optional[_Union[KiwiVmSystemHealthRequest, _Mapping]] = ..., kiwi_vm_system_health_report: _Optional[_Union[KiwiVmSystemHealthReport, _Mapping]] = ..., gpu_memory_check_result: _Optional[_Union[GpuMemoryCheckResult, _Mapping]] = ..., collect_mini_bug_report_request: _Optional[_Union[CollectMiniBugReportRequest, _Mapping]] = ..., cancel_mini_bug_report_collection_request: _Optional[_Union[CancelMiniBugReportCollectionRequest, _Mapping]] = ..., mini_bug_report_result: _Optional[_Union[MiniBugReportResult, _Mapping]] = ..., change_volume_control_request: _Optional[_Union[ChangeVolumeControlRequest, _Mapping]] = ..., change_android_resolution_request: _Optional[_Union[ChangeAndroidResolutionRequest, _Mapping]] = ..., show_about_box_request: _Optional[_Union[ShowAboutBoxRequest, _Mapping]] = ..., kiwi_vm_process_state: _Optional[_Union[KiwiVmProcessState, _Mapping]] = ..., launch_settings_request: _Optional[_Union[LaunchSettingsRequest, _Mapping]] = ..., set_tombstone_proto_state_request: _Optional[_Union[SetTombstoneProtoStateRequest, _Mapping]] = ..., in_app_purchase_hint_request: _Optional[_Union[InAppPurchaseHintRequest, _Mapping]] = ..., compact_guest_processes_memory_request: _Optional[_Union[CompactGuestProcessesMemoryRequest, _Mapping]] = ..., start_trace_request: _Optional[_Union[StartTraceRequest, _Mapping]] = ..., stop_trace_request: _Optional[_Union[StopTraceRequest, _Mapping]] = ..., create_shortcuts_request: _Optional[_Union[CreateShortcutsRequest, _Mapping]] = ..., sleep_vm_request: _Optional[_Union[SleepVmRequest, _Mapping]] = ..., snapshot_vm_request: _Optional[_Union[SnapshotVmRequest, _Mapping]] = ..., kill_vm_request: _Optional[_Union[KillVmRequest, _Mapping]] = ..., snapshot_vm_response: _Optional[_Union[SnapshotVmResponse, _Mapping]] = ..., sleep_vm_response: _Optional[_Union[SleepVmResponse, _Mapping]] = ..., play_protect_scan_request: _Optional[_Union[PlayProtectScanRequest, _Mapping]] = ..., play_protect_scan_result: _Optional[_Union[PlayProtectScanResult, _Mapping]] = ..., allow_foreground_window_request: _Optional[_Union[AllowForegroundWindowRequest, _Mapping]] = ..., android_notification_request: _Optional[_Union[AndroidNotificationRequest, _Mapping]] = ..., add_guest_display_request: _Optional[_Union[AddGuestDisplayRequest, _Mapping]] = ..., add_guest_display_response: _Optional[_Union[AddGuestDisplayResponse, _Mapping]] = ..., set_continuation_deep_link_request: _Optional[_Union[SetContinuationDeepLinkRequest, _Mapping]] = ..., android_notification_action: _Optional[_Union[AndroidNotificationAction, _Mapping]] = ..., sync_session_invariants_request: _Optional[_Union[SyncSessionInvariantsRequest, _Mapping]] = ..., user_state: _Optional[_Union[AndroidUserState, _Mapping]] = ..., create_android_user_request: _Optional[_Union[CreateAndroidUserRequest, _Mapping]] = ..., create_android_user_result: _Optional[_Union[CreateAndroidUserResult, _Mapping]] = ..., remove_android_user_request: _Optional[_Union[RemoveAndroidUserRequest, _Mapping]] = ..., remove_android_user_result: _Optional[_Union[RemoveAndroidUserResult, _Mapping]] = ..., map_hwnd_to_display_id_request: _Optional[_Union[MapHwndToDisplayIdRequest, _Mapping]] = ..., map_hwnd_to_display_id_response: _Optional[_Union[MapHwndToDisplayIdResponse, _Mapping]] = ..., remove_guest_display_request: _Optional[_Union[RemoveGuestDisplayRequest, _Mapping]] = ..., remove_guest_display_response: _Optional[_Union[RemoveGuestDisplayResponse, _Mapping]] = ..., update_windows_clipboard_request: _Optional[_Union[UpdateWindowsClipboardRequest, _Mapping]] = ..., update_android_clipboard_request: _Optional[_Union[UpdateAndroidClipboardRequest, _Mapping]] = ..., change_notification_settings_request: _Optional[_Union[ChangeNotificationSettingsRequest, _Mapping]] = ..., update_notification_settings_request: _Optional[_Union[UpdateNotificationSettingsRequest, _Mapping]] = ..., refresh_windows_notification_setting_request: _Optional[_Union[RefreshWindowsNotificationSettingRequest, _Mapping]] = ..., kiwi_vm_display_state: _Optional[_Union[KiwiVmDisplayState, _Mapping]] = ..., kiwi_vm_audio_states: _Optional[_Union[KiwiVmAudioStates, _Mapping]] = ..., sync_global_state_request: _Optional[_Union[SyncGlobalStateRequest, _Mapping]] = ..., global_state_request: _Optional[_Union[GlobalStateRequest, _Mapping]] = ..., switch_instance_request: _Optional[_Union[SwitchInstanceRequest, _Mapping]] = ..., set_guest_vsync_request: _Optional[_Union[SetGuestVsyncRequest, _Mapping]] = ..., change_cursor_request: _Optional[_Union[ChangeCursorRequest, _Mapping]] = ..., guest_trace_request: _Optional[_Union[GuestTraceRequest, _Mapping]] = ..., guest_trace_result: _Optional[_Union[GuestTraceResult, _Mapping]] = ..., update_profile_info_request: _Optional[_Union[UpdateProfileInfoRequest, _Mapping]] = ..., update_sidebar_state_request: _Optional[_Union[UpdateSidebarStateRequest, _Mapping]] = ..., process_sidebar_user_action_request: _Optional[_Union[ProcessSidebarUserActionRequest, _Mapping]] = ..., show_overlay_subpage_request: _Optional[_Union[ShowOverlaySubpageRequest, _Mapping]] = ..., clear_android_user_request: _Optional[_Union[ClearAndroidUserRequest, _Mapping]] = ..., clear_android_user_result: _Optional[_Union[ClearAndroidUserResult, _Mapping]] = ..., secure_env_state: _Optional[_Union[SecureEnvState, _Mapping]] = ..., toggle_sidebar_visibility_request: _Optional[_Union[ToggleSidebarVisibilityRequest, _Mapping]] = ..., launch_purchase_request: _Optional[_Union[LaunchPurchaseRequest, _Mapping]] = ..., update_library_state_request: _Optional[_Union[UpdateLibraryStateRequest, _Mapping]] = ..., process_purchase_completion_request: _Optional[_Union[ProcessPurchaseCompletionRequest, _Mapping]] = ..., guest_use_kiwi_mouse_request: _Optional[_Union[GuestUseKiwiMouseRequest, _Mapping]] = ..., get_install_location_info_request: _Optional[_Union[GetInstallLocationInfoRequest, _Mapping]] = ..., update_install_location_info_request: _Optional[_Union[UpdateInstallLocationInfoRequest, _Mapping]] = ..., set_secure_env_config_request: _Optional[_Union[SetSecureEnvConfigRequest, _Mapping]] = ..., sharpening_filter_request: _Optional[_Union[SharpeningFilterRequest, _Mapping]] = ..., shared_memory_trace_request: _Optional[_Union[SharedMemoryTraceRequest, _Mapping]] = ..., shared_memory_trace_response: _Optional[_Union[SharedMemoryTraceResponse, _Mapping]] = ..., prepare_purchase_request: _Optional[_Union[PreparePurchaseRequest, _Mapping]] = ..., update_developer_mode_request: _Optional[_Union[UpdateDeveloperModeRequest, _Mapping]] = ..., start_emulator_install_request: _Optional[_Union[StartEmulatorInstallRequest, _Mapping]] = ..., set_window_theme_request: _Optional[_Union[SetWindowThemeRequest, _Mapping]] = ..., file_picker_request: _Optional[_Union[FilePickerRequest, _Mapping]] = ..., file_picker_response: _Optional[_Union[FilePickerResponse, _Mapping]] = ..., prepare_file_for_android_request: _Optional[_Union[PrepareFileForAndroidRequest, _Mapping]] = ..., prepare_file_for_android_response: _Optional[_Union[PrepareFileForAndroidResponse, _Mapping]] = ..., pause_install_request: _Optional[_Union[PauseInstallRequest, _Mapping]] = ..., resume_install_request: _Optional[_Union[ResumeInstallRequest, _Mapping]] = ..., update_developer_mode_response: _Optional[_Union[UpdateDeveloperModeResponse, _Mapping]] = ..., empty_response: _Optional[_Union[EmptyResponse, _Mapping]] = ..., unknown_message_response: _Optional[_Union[UnknownMessageResponse, _Mapping]] = ..., stop_trace_response: _Optional[_Union[StopTraceResponse, _Mapping]] = ...) -> None: ...

class EmptyResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class UnknownMessageResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class LaunchGameRequest(_message.Message):
    __slots__ = ("package_name", "preserve_if_already_running", "title", "class_name", "action", "vm_window_mode", "display_settings", "mouse_input_mode", "version_name", "version_code", "aspect_ratio_limit", "screen_orientation", "resolution_preference", "architecture", "volume_preference", "window_icon_path", "intent_extra", "platform", "notification_key", "launch_source", "user_id", "guest_display_id", "captured_mouse_acceleration", "game_install_referrer", "android_app_library_id", "deep_link_url", "user_profile")
    class IntentExtra(_message.Message):
        __slots__ = ("name", "value")
        NAME_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        name: str
        value: str
        def __init__(self, name: _Optional[str] = ..., value: _Optional[str] = ...) -> None: ...
    PACKAGE_NAME_FIELD_NUMBER: _ClassVar[int]
    PRESERVE_IF_ALREADY_RUNNING_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    CLASS_NAME_FIELD_NUMBER: _ClassVar[int]
    ACTION_FIELD_NUMBER: _ClassVar[int]
    VM_WINDOW_MODE_FIELD_NUMBER: _ClassVar[int]
    DISPLAY_SETTINGS_FIELD_NUMBER: _ClassVar[int]
    MOUSE_INPUT_MODE_FIELD_NUMBER: _ClassVar[int]
    VERSION_NAME_FIELD_NUMBER: _ClassVar[int]
    VERSION_CODE_FIELD_NUMBER: _ClassVar[int]
    ASPECT_RATIO_LIMIT_FIELD_NUMBER: _ClassVar[int]
    SCREEN_ORIENTATION_FIELD_NUMBER: _ClassVar[int]
    RESOLUTION_PREFERENCE_FIELD_NUMBER: _ClassVar[int]
    ARCHITECTURE_FIELD_NUMBER: _ClassVar[int]
    VOLUME_PREFERENCE_FIELD_NUMBER: _ClassVar[int]
    WINDOW_ICON_PATH_FIELD_NUMBER: _ClassVar[int]
    INTENT_EXTRA_FIELD_NUMBER: _ClassVar[int]
    PLATFORM_FIELD_NUMBER: _ClassVar[int]
    NOTIFICATION_KEY_FIELD_NUMBER: _ClassVar[int]
    LAUNCH_SOURCE_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    GUEST_DISPLAY_ID_FIELD_NUMBER: _ClassVar[int]
    CAPTURED_MOUSE_ACCELERATION_FIELD_NUMBER: _ClassVar[int]
    GAME_INSTALL_REFERRER_FIELD_NUMBER: _ClassVar[int]
    ANDROID_APP_LIBRARY_ID_FIELD_NUMBER: _ClassVar[int]
    DEEP_LINK_URL_FIELD_NUMBER: _ClassVar[int]
    USER_PROFILE_FIELD_NUMBER: _ClassVar[int]
    package_name: str
    preserve_if_already_running: bool
    title: str
    class_name: str
    action: str
    vm_window_mode: WindowState.Mode
    display_settings: AndroidDisplaySettings
    mouse_input_mode: App.MouseInputMode
    version_name: str
    version_code: int
    aspect_ratio_limit: App.AspectRatioLimit
    screen_orientation: App.ScreenOrientation
    resolution_preference: _shared_pb2.GameSetting.ResolutionSetting
    architecture: int
    volume_preference: _shared_pb2.GameSetting.VolumeSetting
    window_icon_path: str
    intent_extra: _containers.RepeatedCompositeFieldContainer[LaunchGameRequest.IntentExtra]
    platform: Platform
    notification_key: str
    launch_source: LaunchGameSource
    user_id: _shared_pb2.AndroidUserId
    guest_display_id: int
    captured_mouse_acceleration: bool
    game_install_referrer: str
    android_app_library_id: str
    deep_link_url: str
    user_profile: _shared_pb2.UserProfile
    def __init__(self, package_name: _Optional[str] = ..., preserve_if_already_running: _Optional[bool] = ..., title: _Optional[str] = ..., class_name: _Optional[str] = ..., action: _Optional[str] = ..., vm_window_mode: _Optional[_Union[WindowState.Mode, str]] = ..., display_settings: _Optional[_Union[AndroidDisplaySettings, _Mapping]] = ..., mouse_input_mode: _Optional[_Union[App.MouseInputMode, str]] = ..., version_name: _Optional[str] = ..., version_code: _Optional[int] = ..., aspect_ratio_limit: _Optional[_Union[App.AspectRatioLimit, _Mapping]] = ..., screen_orientation: _Optional[_Union[App.ScreenOrientation, str]] = ..., resolution_preference: _Optional[_Union[_shared_pb2.GameSetting.ResolutionSetting, _Mapping]] = ..., architecture: _Optional[int] = ..., volume_preference: _Optional[_Union[_shared_pb2.GameSetting.VolumeSetting, _Mapping]] = ..., window_icon_path: _Optional[str] = ..., intent_extra: _Optional[_Iterable[_Union[LaunchGameRequest.IntentExtra, _Mapping]]] = ..., platform: _Optional[_Union[Platform, str]] = ..., notification_key: _Optional[str] = ..., launch_source: _Optional[_Union[LaunchGameSource, str]] = ..., user_id: _Optional[_Union[_shared_pb2.AndroidUserId, _Mapping]] = ..., guest_display_id: _Optional[int] = ..., captured_mouse_acceleration: _Optional[bool] = ..., game_install_referrer: _Optional[str] = ..., android_app_library_id: _Optional[str] = ..., deep_link_url: _Optional[str] = ..., user_profile: _Optional[_Union[_shared_pb2.UserProfile, _Mapping]] = ...) -> None: ...

class LaunchGamePcsRequest(_message.Message):
    __slots__ = ("package_name", "preserve_if_already_running", "class_name", "action", "intent_extra", "display_settings", "notification_key", "user_id", "guest_display_id", "pcm_card_index", "user_mouse_speed")
    PACKAGE_NAME_FIELD_NUMBER: _ClassVar[int]
    PRESERVE_IF_ALREADY_RUNNING_FIELD_NUMBER: _ClassVar[int]
    CLASS_NAME_FIELD_NUMBER: _ClassVar[int]
    ACTION_FIELD_NUMBER: _ClassVar[int]
    INTENT_EXTRA_FIELD_NUMBER: _ClassVar[int]
    DISPLAY_SETTINGS_FIELD_NUMBER: _ClassVar[int]
    NOTIFICATION_KEY_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    GUEST_DISPLAY_ID_FIELD_NUMBER: _ClassVar[int]
    PCM_CARD_INDEX_FIELD_NUMBER: _ClassVar[int]
    USER_MOUSE_SPEED_FIELD_NUMBER: _ClassVar[int]
    package_name: str
    preserve_if_already_running: bool
    class_name: str
    action: str
    intent_extra: _containers.RepeatedCompositeFieldContainer[IntentExtra]
    display_settings: AndroidDisplaySettings
    notification_key: str
    user_id: _shared_pb2.AndroidUserId
    guest_display_id: int
    pcm_card_index: int
    user_mouse_speed: int
    def __init__(self, package_name: _Optional[str] = ..., preserve_if_already_running: _Optional[bool] = ..., class_name: _Optional[str] = ..., action: _Optional[str] = ..., intent_extra: _Optional[_Iterable[_Union[IntentExtra, _Mapping]]] = ..., display_settings: _Optional[_Union[AndroidDisplaySettings, _Mapping]] = ..., notification_key: _Optional[str] = ..., user_id: _Optional[_Union[_shared_pb2.AndroidUserId, _Mapping]] = ..., guest_display_id: _Optional[int] = ..., pcm_card_index: _Optional[int] = ..., user_mouse_speed: _Optional[int] = ...) -> None: ...

class IntentExtra(_message.Message):
    __slots__ = ("name", "value")
    NAME_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    name: str
    value: str
    def __init__(self, name: _Optional[str] = ..., value: _Optional[str] = ...) -> None: ...

class UserExitGameRequest(_message.Message):
    __slots__ = ("user_id", "guest_display_id")
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    GUEST_DISPLAY_ID_FIELD_NUMBER: _ClassVar[int]
    user_id: _shared_pb2.AndroidUserId
    guest_display_id: int
    def __init__(self, user_id: _Optional[_Union[_shared_pb2.AndroidUserId, _Mapping]] = ..., guest_display_id: _Optional[int] = ...) -> None: ...

class UserExitGameFromVmRequest(_message.Message):
    __slots__ = ("host_display_id",)
    HOST_DISPLAY_ID_FIELD_NUMBER: _ClassVar[int]
    host_display_id: int
    def __init__(self, host_display_id: _Optional[int] = ...) -> None: ...

class ExitGameRequest(_message.Message):
    __slots__ = ("user_id", "guest_display_id", "package_name")
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    GUEST_DISPLAY_ID_FIELD_NUMBER: _ClassVar[int]
    PACKAGE_NAME_FIELD_NUMBER: _ClassVar[int]
    user_id: _shared_pb2.AndroidUserId
    guest_display_id: int
    package_name: str
    def __init__(self, user_id: _Optional[_Union[_shared_pb2.AndroidUserId, _Mapping]] = ..., guest_display_id: _Optional[int] = ..., package_name: _Optional[str] = ...) -> None: ...

class InstallGameRequest(_message.Message):
    __slots__ = ("package_name", "account_email", "acquisition_token", "attempt_free_purchase", "debug_request", "download_url", "platform", "game_install_referrer", "dynasty_metadata", "user_id", "continuation_reason", "android_app_library_id", "deep_link_url", "volume_id", "package_type", "wpk_version_code", "wpk_version_name", "quiet")
    class PackageType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        PACKAGE_TYPE_UNKNOWN: _ClassVar[InstallGameRequest.PackageType]
        PACKAGE_TYPE_ANDROID: _ClassVar[InstallGameRequest.PackageType]
        PACKAGE_TYPE_PC_LEGACY: _ClassVar[InstallGameRequest.PackageType]
        PACKAGE_TYPE_PC_DMI: _ClassVar[InstallGameRequest.PackageType]
        PACKAGE_TYPE_PC_PMI: _ClassVar[InstallGameRequest.PackageType]
    PACKAGE_TYPE_UNKNOWN: InstallGameRequest.PackageType
    PACKAGE_TYPE_ANDROID: InstallGameRequest.PackageType
    PACKAGE_TYPE_PC_LEGACY: InstallGameRequest.PackageType
    PACKAGE_TYPE_PC_DMI: InstallGameRequest.PackageType
    PACKAGE_TYPE_PC_PMI: InstallGameRequest.PackageType
    PACKAGE_NAME_FIELD_NUMBER: _ClassVar[int]
    ACCOUNT_EMAIL_FIELD_NUMBER: _ClassVar[int]
    ACQUISITION_TOKEN_FIELD_NUMBER: _ClassVar[int]
    ATTEMPT_FREE_PURCHASE_FIELD_NUMBER: _ClassVar[int]
    DEBUG_REQUEST_FIELD_NUMBER: _ClassVar[int]
    DOWNLOAD_URL_FIELD_NUMBER: _ClassVar[int]
    PLATFORM_FIELD_NUMBER: _ClassVar[int]
    GAME_INSTALL_REFERRER_FIELD_NUMBER: _ClassVar[int]
    DYNASTY_METADATA_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    CONTINUATION_REASON_FIELD_NUMBER: _ClassVar[int]
    ANDROID_APP_LIBRARY_ID_FIELD_NUMBER: _ClassVar[int]
    DEEP_LINK_URL_FIELD_NUMBER: _ClassVar[int]
    VOLUME_ID_FIELD_NUMBER: _ClassVar[int]
    PACKAGE_TYPE_FIELD_NUMBER: _ClassVar[int]
    WPK_VERSION_CODE_FIELD_NUMBER: _ClassVar[int]
    WPK_VERSION_NAME_FIELD_NUMBER: _ClassVar[int]
    QUIET_FIELD_NUMBER: _ClassVar[int]
    package_name: str
    account_email: str
    acquisition_token: str
    attempt_free_purchase: bool
    debug_request: bool
    download_url: str
    platform: Platform
    game_install_referrer: str
    dynasty_metadata: _dynasty_metadata_pb2.DynastyMetadata
    user_id: _shared_pb2.AndroidUserId
    continuation_reason: str
    android_app_library_id: str
    deep_link_url: str
    volume_id: _shared_pb2.VolumeId
    package_type: InstallGameRequest.PackageType
    wpk_version_code: int
    wpk_version_name: str
    quiet: bool
    def __init__(self, package_name: _Optional[str] = ..., account_email: _Optional[str] = ..., acquisition_token: _Optional[str] = ..., attempt_free_purchase: _Optional[bool] = ..., debug_request: _Optional[bool] = ..., download_url: _Optional[str] = ..., platform: _Optional[_Union[Platform, str]] = ..., game_install_referrer: _Optional[str] = ..., dynasty_metadata: _Optional[_Union[_dynasty_metadata_pb2.DynastyMetadata, _Mapping]] = ..., user_id: _Optional[_Union[_shared_pb2.AndroidUserId, _Mapping]] = ..., continuation_reason: _Optional[str] = ..., android_app_library_id: _Optional[str] = ..., deep_link_url: _Optional[str] = ..., volume_id: _Optional[_Union[_shared_pb2.VolumeId, _Mapping]] = ..., package_type: _Optional[_Union[InstallGameRequest.PackageType, str]] = ..., wpk_version_code: _Optional[int] = ..., wpk_version_name: _Optional[str] = ..., quiet: _Optional[bool] = ...) -> None: ...

class CancelInstallRequest(_message.Message):
    __slots__ = ("package_name", "platform", "user_id", "android_app_library_id")
    PACKAGE_NAME_FIELD_NUMBER: _ClassVar[int]
    PLATFORM_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    ANDROID_APP_LIBRARY_ID_FIELD_NUMBER: _ClassVar[int]
    package_name: str
    platform: Platform
    user_id: _shared_pb2.AndroidUserId
    android_app_library_id: str
    def __init__(self, package_name: _Optional[str] = ..., platform: _Optional[_Union[Platform, str]] = ..., user_id: _Optional[_Union[_shared_pb2.AndroidUserId, _Mapping]] = ..., android_app_library_id: _Optional[str] = ...) -> None: ...

class PauseInstallRequest(_message.Message):
    __slots__ = ("package_name", "platform", "user_id", "android_app_library_id")
    PACKAGE_NAME_FIELD_NUMBER: _ClassVar[int]
    PLATFORM_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    ANDROID_APP_LIBRARY_ID_FIELD_NUMBER: _ClassVar[int]
    package_name: str
    platform: Platform
    user_id: _shared_pb2.AndroidUserId
    android_app_library_id: str
    def __init__(self, package_name: _Optional[str] = ..., platform: _Optional[_Union[Platform, str]] = ..., user_id: _Optional[_Union[_shared_pb2.AndroidUserId, _Mapping]] = ..., android_app_library_id: _Optional[str] = ...) -> None: ...

class ResumeInstallRequest(_message.Message):
    __slots__ = ("package_name", "platform", "user_id", "android_app_library_id")
    PACKAGE_NAME_FIELD_NUMBER: _ClassVar[int]
    PLATFORM_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    ANDROID_APP_LIBRARY_ID_FIELD_NUMBER: _ClassVar[int]
    package_name: str
    platform: Platform
    user_id: _shared_pb2.AndroidUserId
    android_app_library_id: str
    def __init__(self, package_name: _Optional[str] = ..., platform: _Optional[_Union[Platform, str]] = ..., user_id: _Optional[_Union[_shared_pb2.AndroidUserId, _Mapping]] = ..., android_app_library_id: _Optional[str] = ...) -> None: ...

class UpdateSystemTimeRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class SetLocaleRequest(_message.Message):
    __slots__ = ("language", "country")
    LANGUAGE_FIELD_NUMBER: _ClassVar[int]
    COUNTRY_FIELD_NUMBER: _ClassVar[int]
    language: str
    country: str
    def __init__(self, language: _Optional[str] = ..., country: _Optional[str] = ...) -> None: ...

class SetKeyboardLayoutRequest(_message.Message):
    __slots__ = ("keyboard_layout",)
    KEYBOARD_LAYOUT_FIELD_NUMBER: _ClassVar[int]
    keyboard_layout: str
    def __init__(self, keyboard_layout: _Optional[str] = ...) -> None: ...

class SyncLocalStateRequest(_message.Message):
    __slots__ = ("local_state",)
    LOCAL_STATE_FIELD_NUMBER: _ClassVar[int]
    local_state: _local_state_pb2.LocalState
    def __init__(self, local_state: _Optional[_Union[_local_state_pb2.LocalState, _Mapping]] = ...) -> None: ...

class UpdateLibraryStateRequest(_message.Message):
    __slots__ = ("library_state",)
    LIBRARY_STATE_FIELD_NUMBER: _ClassVar[int]
    library_state: _local_state_pb2.LibraryState
    def __init__(self, library_state: _Optional[_Union[_local_state_pb2.LibraryState, _Mapping]] = ...) -> None: ...

class SyncSessionInvariantsRequest(_message.Message):
    __slots__ = ("session_invariants",)
    SESSION_INVARIANTS_FIELD_NUMBER: _ClassVar[int]
    session_invariants: _battlestar_records_pb2.SessionInvariants
    def __init__(self, session_invariants: _Optional[_Union[_battlestar_records_pb2.SessionInvariants, _Mapping]] = ...) -> None: ...

class SyncGlobalStateRequest(_message.Message):
    __slots__ = ("global_state",)
    GLOBAL_STATE_FIELD_NUMBER: _ClassVar[int]
    global_state: _battlestar_records_pb2.GlobalState
    def __init__(self, global_state: _Optional[_Union[_battlestar_records_pb2.GlobalState, _Mapping]] = ...) -> None: ...

class AddAccountRequest(_message.Message):
    __slots__ = ("email", "auth_code", "user_id")
    EMAIL_FIELD_NUMBER: _ClassVar[int]
    AUTH_CODE_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    email: str
    auth_code: str
    user_id: _shared_pb2.AndroidUserId
    def __init__(self, email: _Optional[str] = ..., auth_code: _Optional[str] = ..., user_id: _Optional[_Union[_shared_pb2.AndroidUserId, _Mapping]] = ...) -> None: ...

class RemoveAccountRequest(_message.Message):
    __slots__ = ("email", "user_id")
    EMAIL_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    email: str
    user_id: _shared_pb2.AndroidUserId
    def __init__(self, email: _Optional[str] = ..., user_id: _Optional[_Union[_shared_pb2.AndroidUserId, _Mapping]] = ...) -> None: ...

class ClearAndroidUserRequest(_message.Message):
    __slots__ = ("user_id", "request_id")
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    REQUEST_ID_FIELD_NUMBER: _ClassVar[int]
    user_id: _shared_pb2.AndroidUserId
    request_id: int
    def __init__(self, user_id: _Optional[_Union[_shared_pb2.AndroidUserId, _Mapping]] = ..., request_id: _Optional[int] = ...) -> None: ...

class ClearAndroidUserResult(_message.Message):
    __slots__ = ("user_id", "result", "request_id")
    class Result(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        RESULT_UNKNOWN: _ClassVar[ClearAndroidUserResult.Result]
        RESULT_FAILED: _ClassVar[ClearAndroidUserResult.Result]
        RESULT_SUCCEEDED: _ClassVar[ClearAndroidUserResult.Result]
    RESULT_UNKNOWN: ClearAndroidUserResult.Result
    RESULT_FAILED: ClearAndroidUserResult.Result
    RESULT_SUCCEEDED: ClearAndroidUserResult.Result
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    RESULT_FIELD_NUMBER: _ClassVar[int]
    REQUEST_ID_FIELD_NUMBER: _ClassVar[int]
    user_id: _shared_pb2.AndroidUserId
    result: ClearAndroidUserResult.Result
    request_id: int
    def __init__(self, user_id: _Optional[_Union[_shared_pb2.AndroidUserId, _Mapping]] = ..., result: _Optional[_Union[ClearAndroidUserResult.Result, str]] = ..., request_id: _Optional[int] = ...) -> None: ...

class OpenDetailsPageRequest(_message.Message):
    __slots__ = ("package_name",)
    PACKAGE_NAME_FIELD_NUMBER: _ClassVar[int]
    package_name: str
    def __init__(self, package_name: _Optional[str] = ...) -> None: ...

class AccountInfo(_message.Message):
    __slots__ = ("account_email", "battlestar_consistency_token", "auth_status")
    ACCOUNT_EMAIL_FIELD_NUMBER: _ClassVar[int]
    BATTLESTAR_CONSISTENCY_TOKEN_FIELD_NUMBER: _ClassVar[int]
    AUTH_STATUS_FIELD_NUMBER: _ClassVar[int]
    account_email: str
    battlestar_consistency_token: str
    auth_status: str
    def __init__(self, account_email: _Optional[str] = ..., battlestar_consistency_token: _Optional[str] = ..., auth_status: _Optional[str] = ...) -> None: ...

class UserStateUpdate(_message.Message):
    __slots__ = ("access_token", "onboarding_required")
    ACCESS_TOKEN_FIELD_NUMBER: _ClassVar[int]
    ONBOARDING_REQUIRED_FIELD_NUMBER: _ClassVar[int]
    access_token: str
    onboarding_required: bool
    def __init__(self, access_token: _Optional[str] = ..., onboarding_required: _Optional[bool] = ...) -> None: ...

class RefreshAccessTokenRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class UninstallGameRequest(_message.Message):
    __slots__ = ("package_name", "platform", "user_id", "android_app_library_id")
    PACKAGE_NAME_FIELD_NUMBER: _ClassVar[int]
    PLATFORM_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    ANDROID_APP_LIBRARY_ID_FIELD_NUMBER: _ClassVar[int]
    package_name: str
    platform: Platform
    user_id: _shared_pb2.AndroidUserId
    android_app_library_id: str
    def __init__(self, package_name: _Optional[str] = ..., platform: _Optional[_Union[Platform, str]] = ..., user_id: _Optional[_Union[_shared_pb2.AndroidUserId, _Mapping]] = ..., android_app_library_id: _Optional[str] = ...) -> None: ...

class FstLoginRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class AccountsChangeFailure(_message.Message):
    __slots__ = ("account_email", "change_type", "failure_reason")
    class ChangeType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        UNSPECIFIED: _ClassVar[AccountsChangeFailure.ChangeType]
        ADD: _ClassVar[AccountsChangeFailure.ChangeType]
        REMOVE: _ClassVar[AccountsChangeFailure.ChangeType]
    UNSPECIFIED: AccountsChangeFailure.ChangeType
    ADD: AccountsChangeFailure.ChangeType
    REMOVE: AccountsChangeFailure.ChangeType
    class FailureReason(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        UNKNOWN: _ClassVar[AccountsChangeFailure.FailureReason]
        NETWORK_ERROR: _ClassVar[AccountsChangeFailure.FailureReason]
        SERVICE_UNAVAILABLE: _ClassVar[AccountsChangeFailure.FailureReason]
        INTERNAL_ERROR: _ClassVar[AccountsChangeFailure.FailureReason]
    UNKNOWN: AccountsChangeFailure.FailureReason
    NETWORK_ERROR: AccountsChangeFailure.FailureReason
    SERVICE_UNAVAILABLE: AccountsChangeFailure.FailureReason
    INTERNAL_ERROR: AccountsChangeFailure.FailureReason
    ACCOUNT_EMAIL_FIELD_NUMBER: _ClassVar[int]
    CHANGE_TYPE_FIELD_NUMBER: _ClassVar[int]
    FAILURE_REASON_FIELD_NUMBER: _ClassVar[int]
    account_email: str
    change_type: AccountsChangeFailure.ChangeType
    failure_reason: AccountsChangeFailure.FailureReason
    def __init__(self, account_email: _Optional[str] = ..., change_type: _Optional[_Union[AccountsChangeFailure.ChangeType, str]] = ..., failure_reason: _Optional[_Union[AccountsChangeFailure.FailureReason, str]] = ...) -> None: ...

class Locale(_message.Message):
    __slots__ = ("language", "country")
    LANGUAGE_FIELD_NUMBER: _ClassVar[int]
    COUNTRY_FIELD_NUMBER: _ClassVar[int]
    language: str
    country: str
    def __init__(self, language: _Optional[str] = ..., country: _Optional[str] = ...) -> None: ...

class KeyboardLayout(_message.Message):
    __slots__ = ("layout_name",)
    LAYOUT_NAME_FIELD_NUMBER: _ClassVar[int]
    layout_name: str
    def __init__(self, layout_name: _Optional[str] = ...) -> None: ...

class Settings(_message.Message):
    __slots__ = ("locale", "keyboard_layout")
    LOCALE_FIELD_NUMBER: _ClassVar[int]
    KEYBOARD_LAYOUT_FIELD_NUMBER: _ClassVar[int]
    locale: Locale
    keyboard_layout: KeyboardLayout
    def __init__(self, locale: _Optional[_Union[Locale, _Mapping]] = ..., keyboard_layout: _Optional[_Union[KeyboardLayout, _Mapping]] = ...) -> None: ...

class KeyboardLayoutUpdateFailure(_message.Message):
    __slots__ = ("requested_layout_name", "failure_reason")
    class FailureReason(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        UNKNOWN: _ClassVar[KeyboardLayoutUpdateFailure.FailureReason]
        BAD_REQUEST: _ClassVar[KeyboardLayoutUpdateFailure.FailureReason]
    UNKNOWN: KeyboardLayoutUpdateFailure.FailureReason
    BAD_REQUEST: KeyboardLayoutUpdateFailure.FailureReason
    REQUESTED_LAYOUT_NAME_FIELD_NUMBER: _ClassVar[int]
    FAILURE_REASON_FIELD_NUMBER: _ClassVar[int]
    requested_layout_name: str
    failure_reason: KeyboardLayoutUpdateFailure.FailureReason
    def __init__(self, requested_layout_name: _Optional[str] = ..., failure_reason: _Optional[_Union[KeyboardLayoutUpdateFailure.FailureReason, str]] = ...) -> None: ...

class LocaleUpdateFailure(_message.Message):
    __slots__ = ("requested_locale", "failure_reason")
    class FailureReason(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        UNKNOWN: _ClassVar[LocaleUpdateFailure.FailureReason]
        BAD_REQUEST: _ClassVar[LocaleUpdateFailure.FailureReason]
    UNKNOWN: LocaleUpdateFailure.FailureReason
    BAD_REQUEST: LocaleUpdateFailure.FailureReason
    REQUESTED_LOCALE_FIELD_NUMBER: _ClassVar[int]
    FAILURE_REASON_FIELD_NUMBER: _ClassVar[int]
    requested_locale: Locale
    failure_reason: LocaleUpdateFailure.FailureReason
    def __init__(self, requested_locale: _Optional[_Union[Locale, _Mapping]] = ..., failure_reason: _Optional[_Union[LocaleUpdateFailure.FailureReason, str]] = ...) -> None: ...

class TaskLaunchFailure(_message.Message):
    __slots__ = ("package_name", "failure_reason")
    class FailureReason(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        UNKNOWN: _ClassVar[TaskLaunchFailure.FailureReason]
        CANCELED: _ClassVar[TaskLaunchFailure.FailureReason]
        BAD_REQUEST: _ClassVar[TaskLaunchFailure.FailureReason]
        FORCE_STOP_ERROR: _ClassVar[TaskLaunchFailure.FailureReason]
        SET_DISPLAY_ERROR: _ClassVar[TaskLaunchFailure.FailureReason]
        NO_LAUNCH_INTENT: _ClassVar[TaskLaunchFailure.FailureReason]
        ACTIVITY_RESOLUTION_ERROR: _ClassVar[TaskLaunchFailure.FailureReason]
        KIWI_SERVICE_MISSING: _ClassVar[TaskLaunchFailure.FailureReason]
        KIWI_SERVICE_RPC_FAILURE: _ClassVar[TaskLaunchFailure.FailureReason]
    UNKNOWN: TaskLaunchFailure.FailureReason
    CANCELED: TaskLaunchFailure.FailureReason
    BAD_REQUEST: TaskLaunchFailure.FailureReason
    FORCE_STOP_ERROR: TaskLaunchFailure.FailureReason
    SET_DISPLAY_ERROR: TaskLaunchFailure.FailureReason
    NO_LAUNCH_INTENT: TaskLaunchFailure.FailureReason
    ACTIVITY_RESOLUTION_ERROR: TaskLaunchFailure.FailureReason
    KIWI_SERVICE_MISSING: TaskLaunchFailure.FailureReason
    KIWI_SERVICE_RPC_FAILURE: TaskLaunchFailure.FailureReason
    PACKAGE_NAME_FIELD_NUMBER: _ClassVar[int]
    FAILURE_REASON_FIELD_NUMBER: _ClassVar[int]
    package_name: str
    failure_reason: TaskLaunchFailure.FailureReason
    def __init__(self, package_name: _Optional[str] = ..., failure_reason: _Optional[_Union[TaskLaunchFailure.FailureReason, str]] = ...) -> None: ...

class AndroidUserState(_message.Message):
    __slots__ = ("user_id", "phonesky_readiness_state", "apps", "tasks", "task_launch_failures", "android_accounts", "accounts_change_failures", "android_install_sessions", "android_uninstall_sessions", "user_settings_change_failure", "user_removed", "version")
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    PHONESKY_READINESS_STATE_FIELD_NUMBER: _ClassVar[int]
    APPS_FIELD_NUMBER: _ClassVar[int]
    TASKS_FIELD_NUMBER: _ClassVar[int]
    TASK_LAUNCH_FAILURES_FIELD_NUMBER: _ClassVar[int]
    ANDROID_ACCOUNTS_FIELD_NUMBER: _ClassVar[int]
    ACCOUNTS_CHANGE_FAILURES_FIELD_NUMBER: _ClassVar[int]
    ANDROID_INSTALL_SESSIONS_FIELD_NUMBER: _ClassVar[int]
    ANDROID_UNINSTALL_SESSIONS_FIELD_NUMBER: _ClassVar[int]
    USER_SETTINGS_CHANGE_FAILURE_FIELD_NUMBER: _ClassVar[int]
    USER_REMOVED_FIELD_NUMBER: _ClassVar[int]
    VERSION_FIELD_NUMBER: _ClassVar[int]
    user_id: _shared_pb2.AndroidUserId
    phonesky_readiness_state: PhoneskyReadinessState
    apps: AndroidApps
    tasks: AndroidTasks
    task_launch_failures: _containers.RepeatedCompositeFieldContainer[TaskLaunchFailure]
    android_accounts: AndroidAccounts
    accounts_change_failures: _containers.RepeatedCompositeFieldContainer[AccountsChangeFailure]
    android_install_sessions: AndroidInstallSessions
    android_uninstall_sessions: AndroidUninstallSessions
    user_settings_change_failure: _containers.RepeatedCompositeFieldContainer[UserSettingsChangeFailure]
    user_removed: bool
    version: int
    def __init__(self, user_id: _Optional[_Union[_shared_pb2.AndroidUserId, _Mapping]] = ..., phonesky_readiness_state: _Optional[_Union[PhoneskyReadinessState, _Mapping]] = ..., apps: _Optional[_Union[AndroidApps, _Mapping]] = ..., tasks: _Optional[_Union[AndroidTasks, _Mapping]] = ..., task_launch_failures: _Optional[_Iterable[_Union[TaskLaunchFailure, _Mapping]]] = ..., android_accounts: _Optional[_Union[AndroidAccounts, _Mapping]] = ..., accounts_change_failures: _Optional[_Iterable[_Union[AccountsChangeFailure, _Mapping]]] = ..., android_install_sessions: _Optional[_Union[AndroidInstallSessions, _Mapping]] = ..., android_uninstall_sessions: _Optional[_Union[AndroidUninstallSessions, _Mapping]] = ..., user_settings_change_failure: _Optional[_Iterable[_Union[UserSettingsChangeFailure, _Mapping]]] = ..., user_removed: _Optional[bool] = ..., version: _Optional[int] = ...) -> None: ...

class CreateAndroidUserRequest(_message.Message):
    __slots__ = ("user_creation_id",)
    USER_CREATION_ID_FIELD_NUMBER: _ClassVar[int]
    user_creation_id: int
    def __init__(self, user_creation_id: _Optional[int] = ...) -> None: ...

class CreateAndroidUserResult(_message.Message):
    __slots__ = ("user_id", "user_serial_number", "user_creation_id", "result")
    class Result(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        RESULT_UNKNOWN: _ClassVar[CreateAndroidUserResult.Result]
        RESULT_FAILED: _ClassVar[CreateAndroidUserResult.Result]
        RESULT_SUCCEEDED: _ClassVar[CreateAndroidUserResult.Result]
    RESULT_UNKNOWN: CreateAndroidUserResult.Result
    RESULT_FAILED: CreateAndroidUserResult.Result
    RESULT_SUCCEEDED: CreateAndroidUserResult.Result
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    USER_SERIAL_NUMBER_FIELD_NUMBER: _ClassVar[int]
    USER_CREATION_ID_FIELD_NUMBER: _ClassVar[int]
    RESULT_FIELD_NUMBER: _ClassVar[int]
    user_id: _shared_pb2.AndroidUserId
    user_serial_number: int
    user_creation_id: int
    result: CreateAndroidUserResult.Result
    def __init__(self, user_id: _Optional[_Union[_shared_pb2.AndroidUserId, _Mapping]] = ..., user_serial_number: _Optional[int] = ..., user_creation_id: _Optional[int] = ..., result: _Optional[_Union[CreateAndroidUserResult.Result, str]] = ...) -> None: ...

class RemoveAndroidUserRequest(_message.Message):
    __slots__ = ("user_id",)
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    user_id: _shared_pb2.AndroidUserId
    def __init__(self, user_id: _Optional[_Union[_shared_pb2.AndroidUserId, _Mapping]] = ...) -> None: ...

class RemoveAndroidUserResult(_message.Message):
    __slots__ = ("user_id", "result")
    class Result(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        RESULT_UNKNOWN: _ClassVar[RemoveAndroidUserResult.Result]
        RESULT_FAILED: _ClassVar[RemoveAndroidUserResult.Result]
        RESULT_SUCCEEDED: _ClassVar[RemoveAndroidUserResult.Result]
    RESULT_UNKNOWN: RemoveAndroidUserResult.Result
    RESULT_FAILED: RemoveAndroidUserResult.Result
    RESULT_SUCCEEDED: RemoveAndroidUserResult.Result
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    RESULT_FIELD_NUMBER: _ClassVar[int]
    user_id: _shared_pb2.AndroidUserId
    result: RemoveAndroidUserResult.Result
    def __init__(self, user_id: _Optional[_Union[_shared_pb2.AndroidUserId, _Mapping]] = ..., result: _Optional[_Union[RemoveAndroidUserResult.Result, str]] = ...) -> None: ...

class ToggleSidebarVisibilityRequest(_message.Message):
    __slots__ = ("guest_display_id",)
    GUEST_DISPLAY_ID_FIELD_NUMBER: _ClassVar[int]
    guest_display_id: int
    def __init__(self, guest_display_id: _Optional[int] = ...) -> None: ...

class DeveloperModeState(_message.Message):
    __slots__ = ("adb_enabled",)
    ADB_ENABLED_FIELD_NUMBER: _ClassVar[int]
    adb_enabled: bool
    def __init__(self, adb_enabled: _Optional[bool] = ...) -> None: ...

class PlayClientServiceState(_message.Message):
    __slots__ = ("settings", "keyboard_layout_update_failures", "locale_update_failures", "mode", "android_display_settings", "overlay_visibility", "memory_pressure_event", "android_displays", "audio_devices", "android_users", "overlay_state", "developer_mode_state")
    class OverlayVisibility(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        UNKNOWN: _ClassVar[PlayClientServiceState.OverlayVisibility]
        NOT_VISIBLE: _ClassVar[PlayClientServiceState.OverlayVisibility]
        VISIBLE: _ClassVar[PlayClientServiceState.OverlayVisibility]
    UNKNOWN: PlayClientServiceState.OverlayVisibility
    NOT_VISIBLE: PlayClientServiceState.OverlayVisibility
    VISIBLE: PlayClientServiceState.OverlayVisibility
    SETTINGS_FIELD_NUMBER: _ClassVar[int]
    KEYBOARD_LAYOUT_UPDATE_FAILURES_FIELD_NUMBER: _ClassVar[int]
    LOCALE_UPDATE_FAILURES_FIELD_NUMBER: _ClassVar[int]
    MODE_FIELD_NUMBER: _ClassVar[int]
    ANDROID_DISPLAY_SETTINGS_FIELD_NUMBER: _ClassVar[int]
    OVERLAY_VISIBILITY_FIELD_NUMBER: _ClassVar[int]
    MEMORY_PRESSURE_EVENT_FIELD_NUMBER: _ClassVar[int]
    ANDROID_DISPLAYS_FIELD_NUMBER: _ClassVar[int]
    AUDIO_DEVICES_FIELD_NUMBER: _ClassVar[int]
    ANDROID_USERS_FIELD_NUMBER: _ClassVar[int]
    OVERLAY_STATE_FIELD_NUMBER: _ClassVar[int]
    DEVELOPER_MODE_STATE_FIELD_NUMBER: _ClassVar[int]
    settings: Settings
    keyboard_layout_update_failures: _containers.RepeatedCompositeFieldContainer[KeyboardLayoutUpdateFailure]
    locale_update_failures: _containers.RepeatedCompositeFieldContainer[LocaleUpdateFailure]
    mode: GuestMode
    android_display_settings: AndroidDisplaySettings
    overlay_visibility: PlayClientServiceState.OverlayVisibility
    memory_pressure_event: MemoryPressureEvent
    android_displays: AndroidDisplays
    audio_devices: AudioDevices
    android_users: AndroidUsers
    overlay_state: OverlayState
    developer_mode_state: DeveloperModeState
    def __init__(self, settings: _Optional[_Union[Settings, _Mapping]] = ..., keyboard_layout_update_failures: _Optional[_Iterable[_Union[KeyboardLayoutUpdateFailure, _Mapping]]] = ..., locale_update_failures: _Optional[_Iterable[_Union[LocaleUpdateFailure, _Mapping]]] = ..., mode: _Optional[_Union[GuestMode, str]] = ..., android_display_settings: _Optional[_Union[AndroidDisplaySettings, _Mapping]] = ..., overlay_visibility: _Optional[_Union[PlayClientServiceState.OverlayVisibility, str]] = ..., memory_pressure_event: _Optional[_Union[MemoryPressureEvent, _Mapping]] = ..., android_displays: _Optional[_Union[AndroidDisplays, _Mapping]] = ..., audio_devices: _Optional[_Union[AudioDevices, _Mapping]] = ..., android_users: _Optional[_Union[AndroidUsers, _Mapping]] = ..., overlay_state: _Optional[_Union[OverlayState, _Mapping]] = ..., developer_mode_state: _Optional[_Union[DeveloperModeState, _Mapping]] = ...) -> None: ...

class UpdateDeveloperModeRequest(_message.Message):
    __slots__ = ("developer_mode_state", "request_id")
    DEVELOPER_MODE_STATE_FIELD_NUMBER: _ClassVar[int]
    REQUEST_ID_FIELD_NUMBER: _ClassVar[int]
    developer_mode_state: DeveloperModeState
    request_id: int
    def __init__(self, developer_mode_state: _Optional[_Union[DeveloperModeState, _Mapping]] = ..., request_id: _Optional[int] = ...) -> None: ...

class UpdateDeveloperModeResponse(_message.Message):
    __slots__ = ("success", "request_id")
    SUCCESS_FIELD_NUMBER: _ClassVar[int]
    REQUEST_ID_FIELD_NUMBER: _ClassVar[int]
    success: bool
    request_id: int
    def __init__(self, success: _Optional[bool] = ..., request_id: _Optional[int] = ...) -> None: ...

class AndroidUsers(_message.Message):
    __slots__ = ("android_users",)
    class AndroidUser(_message.Message):
        __slots__ = ("user_id", "user_serial_number", "running_state")
        class RunningState(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
            __slots__ = ()
            UNKNOWN: _ClassVar[AndroidUsers.AndroidUser.RunningState]
            RUNNING: _ClassVar[AndroidUsers.AndroidUser.RunningState]
            STOPPING: _ClassVar[AndroidUsers.AndroidUser.RunningState]
            STOPPED: _ClassVar[AndroidUsers.AndroidUser.RunningState]
        UNKNOWN: AndroidUsers.AndroidUser.RunningState
        RUNNING: AndroidUsers.AndroidUser.RunningState
        STOPPING: AndroidUsers.AndroidUser.RunningState
        STOPPED: AndroidUsers.AndroidUser.RunningState
        USER_ID_FIELD_NUMBER: _ClassVar[int]
        USER_SERIAL_NUMBER_FIELD_NUMBER: _ClassVar[int]
        RUNNING_STATE_FIELD_NUMBER: _ClassVar[int]
        user_id: _shared_pb2.AndroidUserId
        user_serial_number: int
        running_state: AndroidUsers.AndroidUser.RunningState
        def __init__(self, user_id: _Optional[_Union[_shared_pb2.AndroidUserId, _Mapping]] = ..., user_serial_number: _Optional[int] = ..., running_state: _Optional[_Union[AndroidUsers.AndroidUser.RunningState, str]] = ...) -> None: ...
    ANDROID_USERS_FIELD_NUMBER: _ClassVar[int]
    android_users: _containers.RepeatedCompositeFieldContainer[AndroidUsers.AndroidUser]
    def __init__(self, android_users: _Optional[_Iterable[_Union[AndroidUsers.AndroidUser, _Mapping]]] = ...) -> None: ...

class ChangeVolumeControlRequest(_message.Message):
    __slots__ = ("volume_level", "is_muted", "user_id", "guest_display_id")
    VOLUME_LEVEL_FIELD_NUMBER: _ClassVar[int]
    IS_MUTED_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    GUEST_DISPLAY_ID_FIELD_NUMBER: _ClassVar[int]
    volume_level: float
    is_muted: bool
    user_id: _shared_pb2.AndroidUserId
    guest_display_id: int
    def __init__(self, volume_level: _Optional[float] = ..., is_muted: _Optional[bool] = ..., user_id: _Optional[_Union[_shared_pb2.AndroidUserId, _Mapping]] = ..., guest_display_id: _Optional[int] = ...) -> None: ...

class DisplaySize(_message.Message):
    __slots__ = ("width", "height")
    WIDTH_FIELD_NUMBER: _ClassVar[int]
    HEIGHT_FIELD_NUMBER: _ClassVar[int]
    width: int
    height: int
    def __init__(self, width: _Optional[int] = ..., height: _Optional[int] = ...) -> None: ...

class AndroidDisplaySettings(_message.Message):
    __slots__ = ("display_density", "display_size", "available_display_sizes", "vsync_period_ns", "fps_cap", "available_fps_caps", "sharpening_enabled")
    DISPLAY_DENSITY_FIELD_NUMBER: _ClassVar[int]
    DISPLAY_SIZE_FIELD_NUMBER: _ClassVar[int]
    AVAILABLE_DISPLAY_SIZES_FIELD_NUMBER: _ClassVar[int]
    VSYNC_PERIOD_NS_FIELD_NUMBER: _ClassVar[int]
    FPS_CAP_FIELD_NUMBER: _ClassVar[int]
    AVAILABLE_FPS_CAPS_FIELD_NUMBER: _ClassVar[int]
    SHARPENING_ENABLED_FIELD_NUMBER: _ClassVar[int]
    display_density: int
    display_size: DisplaySize
    available_display_sizes: _containers.RepeatedCompositeFieldContainer[DisplaySize]
    vsync_period_ns: int
    fps_cap: int
    available_fps_caps: _containers.RepeatedScalarFieldContainer[int]
    sharpening_enabled: bool
    def __init__(self, display_density: _Optional[int] = ..., display_size: _Optional[_Union[DisplaySize, _Mapping]] = ..., available_display_sizes: _Optional[_Iterable[_Union[DisplaySize, _Mapping]]] = ..., vsync_period_ns: _Optional[int] = ..., fps_cap: _Optional[int] = ..., available_fps_caps: _Optional[_Iterable[int]] = ..., sharpening_enabled: _Optional[bool] = ...) -> None: ...

class AndroidApps(_message.Message):
    __slots__ = ("last_updated_timestamp_ms", "installed_apps")
    LAST_UPDATED_TIMESTAMP_MS_FIELD_NUMBER: _ClassVar[int]
    INSTALLED_APPS_FIELD_NUMBER: _ClassVar[int]
    last_updated_timestamp_ms: int
    installed_apps: _containers.RepeatedCompositeFieldContainer[App]
    def __init__(self, last_updated_timestamp_ms: _Optional[int] = ..., installed_apps: _Optional[_Iterable[_Union[App, _Mapping]]] = ...) -> None: ...

class AndroidTasks(_message.Message):
    __slots__ = ("last_updated_timestamp_ms", "running_tasks")
    LAST_UPDATED_TIMESTAMP_MS_FIELD_NUMBER: _ClassVar[int]
    RUNNING_TASKS_FIELD_NUMBER: _ClassVar[int]
    last_updated_timestamp_ms: int
    running_tasks: _containers.RepeatedCompositeFieldContainer[AndroidTask]
    def __init__(self, last_updated_timestamp_ms: _Optional[int] = ..., running_tasks: _Optional[_Iterable[_Union[AndroidTask, _Mapping]]] = ...) -> None: ...

class AndroidAccounts(_message.Message):
    __slots__ = ("last_updated_timestamp_ms", "accounts")
    LAST_UPDATED_TIMESTAMP_MS_FIELD_NUMBER: _ClassVar[int]
    ACCOUNTS_FIELD_NUMBER: _ClassVar[int]
    last_updated_timestamp_ms: int
    accounts: _containers.RepeatedCompositeFieldContainer[AccountInfo]
    def __init__(self, last_updated_timestamp_ms: _Optional[int] = ..., accounts: _Optional[_Iterable[_Union[AccountInfo, _Mapping]]] = ...) -> None: ...

class PciAddress(_message.Message):
    __slots__ = ("domain", "bus", "device", "function")
    DOMAIN_FIELD_NUMBER: _ClassVar[int]
    BUS_FIELD_NUMBER: _ClassVar[int]
    DEVICE_FIELD_NUMBER: _ClassVar[int]
    FUNCTION_FIELD_NUMBER: _ClassVar[int]
    domain: int
    bus: int
    device: int
    function: int
    def __init__(self, domain: _Optional[int] = ..., bus: _Optional[int] = ..., device: _Optional[int] = ..., function: _Optional[int] = ...) -> None: ...

class AudioDevices(_message.Message):
    __slots__ = ("last_updated_timestamp_ms", "audio_devices")
    LAST_UPDATED_TIMESTAMP_MS_FIELD_NUMBER: _ClassVar[int]
    AUDIO_DEVICES_FIELD_NUMBER: _ClassVar[int]
    last_updated_timestamp_ms: int
    audio_devices: _containers.RepeatedCompositeFieldContainer[AudioDeviceMetadata]
    def __init__(self, last_updated_timestamp_ms: _Optional[int] = ..., audio_devices: _Optional[_Iterable[_Union[AudioDeviceMetadata, _Mapping]]] = ...) -> None: ...

class AudioDeviceMetadata(_message.Message):
    __slots__ = ("pci_address", "pcm_card", "card_type")
    PCI_ADDRESS_FIELD_NUMBER: _ClassVar[int]
    PCM_CARD_FIELD_NUMBER: _ClassVar[int]
    CARD_TYPE_FIELD_NUMBER: _ClassVar[int]
    pci_address: PciAddress
    pcm_card: int
    card_type: AlsaDeviceType
    def __init__(self, pci_address: _Optional[_Union[PciAddress, _Mapping]] = ..., pcm_card: _Optional[int] = ..., card_type: _Optional[_Union[AlsaDeviceType, str]] = ...) -> None: ...

class AndroidDisplays(_message.Message):
    __slots__ = ("last_updated_timestamp_ms", "displays")
    LAST_UPDATED_TIMESTAMP_MS_FIELD_NUMBER: _ClassVar[int]
    DISPLAYS_FIELD_NUMBER: _ClassVar[int]
    last_updated_timestamp_ms: int
    displays: _containers.RepeatedCompositeFieldContainer[AndroidDisplayMetadata]
    def __init__(self, last_updated_timestamp_ms: _Optional[int] = ..., displays: _Optional[_Iterable[_Union[AndroidDisplayMetadata, _Mapping]]] = ...) -> None: ...

class AndroidDisplayMetadata(_message.Message):
    __slots__ = ("android_display_id", "android_display_settings", "overlay_visibility", "foreground_task", "overlay_state", "stopped_task")
    class OverlayVisibility(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        OVERLAY_VISIBILITY_UNKNOWN: _ClassVar[AndroidDisplayMetadata.OverlayVisibility]
        OVERLAY_VISIBILITY_NOT_VISIBLE: _ClassVar[AndroidDisplayMetadata.OverlayVisibility]
        OVERLAY_VISIBILITY_VISIBLE: _ClassVar[AndroidDisplayMetadata.OverlayVisibility]
    OVERLAY_VISIBILITY_UNKNOWN: AndroidDisplayMetadata.OverlayVisibility
    OVERLAY_VISIBILITY_NOT_VISIBLE: AndroidDisplayMetadata.OverlayVisibility
    OVERLAY_VISIBILITY_VISIBLE: AndroidDisplayMetadata.OverlayVisibility
    ANDROID_DISPLAY_ID_FIELD_NUMBER: _ClassVar[int]
    ANDROID_DISPLAY_SETTINGS_FIELD_NUMBER: _ClassVar[int]
    OVERLAY_VISIBILITY_FIELD_NUMBER: _ClassVar[int]
    FOREGROUND_TASK_FIELD_NUMBER: _ClassVar[int]
    OVERLAY_STATE_FIELD_NUMBER: _ClassVar[int]
    STOPPED_TASK_FIELD_NUMBER: _ClassVar[int]
    android_display_id: int
    android_display_settings: AndroidDisplaySettings
    overlay_visibility: AndroidDisplayMetadata.OverlayVisibility
    foreground_task: AndroidTask
    overlay_state: OverlayState
    stopped_task: AndroidTask
    def __init__(self, android_display_id: _Optional[int] = ..., android_display_settings: _Optional[_Union[AndroidDisplaySettings, _Mapping]] = ..., overlay_visibility: _Optional[_Union[AndroidDisplayMetadata.OverlayVisibility, str]] = ..., foreground_task: _Optional[_Union[AndroidTask, _Mapping]] = ..., overlay_state: _Optional[_Union[OverlayState, _Mapping]] = ..., stopped_task: _Optional[_Union[AndroidTask, _Mapping]] = ...) -> None: ...

class OverlayState(_message.Message):
    __slots__ = ("overlay_visibility", "game_control_hints_enabled", "game_control_hints_button_state")
    class OverlayVisibility(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        OVERLAY_VISIBILITY_UNKNOWN: _ClassVar[OverlayState.OverlayVisibility]
        OVERLAY_VISIBILITY_NOT_VISIBLE: _ClassVar[OverlayState.OverlayVisibility]
        OVERLAY_VISIBILITY_VISIBLE: _ClassVar[OverlayState.OverlayVisibility]
    OVERLAY_VISIBILITY_UNKNOWN: OverlayState.OverlayVisibility
    OVERLAY_VISIBILITY_NOT_VISIBLE: OverlayState.OverlayVisibility
    OVERLAY_VISIBILITY_VISIBLE: OverlayState.OverlayVisibility
    OVERLAY_VISIBILITY_FIELD_NUMBER: _ClassVar[int]
    GAME_CONTROL_HINTS_ENABLED_FIELD_NUMBER: _ClassVar[int]
    GAME_CONTROL_HINTS_BUTTON_STATE_FIELD_NUMBER: _ClassVar[int]
    overlay_visibility: OverlayState.OverlayVisibility
    game_control_hints_enabled: bool
    game_control_hints_button_state: _shared_pb2.ButtonState
    def __init__(self, overlay_visibility: _Optional[_Union[OverlayState.OverlayVisibility, str]] = ..., game_control_hints_enabled: _Optional[bool] = ..., game_control_hints_button_state: _Optional[_Union[_shared_pb2.ButtonState, str]] = ...) -> None: ...

class AndroidInstallSessions(_message.Message):
    __slots__ = ("last_updated_timestamp_ms", "install_sessions")
    LAST_UPDATED_TIMESTAMP_MS_FIELD_NUMBER: _ClassVar[int]
    INSTALL_SESSIONS_FIELD_NUMBER: _ClassVar[int]
    last_updated_timestamp_ms: int
    install_sessions: _containers.RepeatedCompositeFieldContainer[AndroidInstallSession]
    def __init__(self, last_updated_timestamp_ms: _Optional[int] = ..., install_sessions: _Optional[_Iterable[_Union[AndroidInstallSession, _Mapping]]] = ...) -> None: ...

class AndroidUninstallSessions(_message.Message):
    __slots__ = ("last_updated_timestamp_ms", "uninstall_sessions")
    LAST_UPDATED_TIMESTAMP_MS_FIELD_NUMBER: _ClassVar[int]
    UNINSTALL_SESSIONS_FIELD_NUMBER: _ClassVar[int]
    last_updated_timestamp_ms: int
    uninstall_sessions: _containers.RepeatedCompositeFieldContainer[AndroidUninstallSession]
    def __init__(self, last_updated_timestamp_ms: _Optional[int] = ..., uninstall_sessions: _Optional[_Iterable[_Union[AndroidUninstallSession, _Mapping]]] = ...) -> None: ...

class MemoryPressureEvent(_message.Message):
    __slots__ = ("last_updated_timestamp_ms", "pcs_trim_level")
    class TrimLevel(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        UNKNOWN: _ClassVar[MemoryPressureEvent.TrimLevel]
        MEMORY_COMPLETE: _ClassVar[MemoryPressureEvent.TrimLevel]
        MEMORY_MODERATE: _ClassVar[MemoryPressureEvent.TrimLevel]
        MEMORY_BACKGROUND: _ClassVar[MemoryPressureEvent.TrimLevel]
        MEMORY_UI_HIDDEN: _ClassVar[MemoryPressureEvent.TrimLevel]
        MEMORY_RUNNING_CRITICAL: _ClassVar[MemoryPressureEvent.TrimLevel]
        MEMORY_RUNNING_LOW: _ClassVar[MemoryPressureEvent.TrimLevel]
        MEMORY_RUNNING_MODERATE: _ClassVar[MemoryPressureEvent.TrimLevel]
    UNKNOWN: MemoryPressureEvent.TrimLevel
    MEMORY_COMPLETE: MemoryPressureEvent.TrimLevel
    MEMORY_MODERATE: MemoryPressureEvent.TrimLevel
    MEMORY_BACKGROUND: MemoryPressureEvent.TrimLevel
    MEMORY_UI_HIDDEN: MemoryPressureEvent.TrimLevel
    MEMORY_RUNNING_CRITICAL: MemoryPressureEvent.TrimLevel
    MEMORY_RUNNING_LOW: MemoryPressureEvent.TrimLevel
    MEMORY_RUNNING_MODERATE: MemoryPressureEvent.TrimLevel
    LAST_UPDATED_TIMESTAMP_MS_FIELD_NUMBER: _ClassVar[int]
    PCS_TRIM_LEVEL_FIELD_NUMBER: _ClassVar[int]
    last_updated_timestamp_ms: int
    pcs_trim_level: MemoryPressureEvent.TrimLevel
    def __init__(self, last_updated_timestamp_ms: _Optional[int] = ..., pcs_trim_level: _Optional[_Union[MemoryPressureEvent.TrimLevel, str]] = ...) -> None: ...

class UserSettingsChangeFailure(_message.Message):
    __slots__ = ("setting", "reason")
    class UserSetting(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        ENABLE_AUTO_UPDATE: _ClassVar[UserSettingsChangeFailure.UserSetting]
        ENABLE_USAGE_DIAGNOSTICS_REPORTING: _ClassVar[UserSettingsChangeFailure.UserSetting]
        ENABLE_BATTLESTAR_AUTO_UPDATE: _ClassVar[UserSettingsChangeFailure.UserSetting]
    ENABLE_AUTO_UPDATE: UserSettingsChangeFailure.UserSetting
    ENABLE_USAGE_DIAGNOSTICS_REPORTING: UserSettingsChangeFailure.UserSetting
    ENABLE_BATTLESTAR_AUTO_UPDATE: UserSettingsChangeFailure.UserSetting
    class FailureReason(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        UNKNOWN_SETTING: _ClassVar[UserSettingsChangeFailure.FailureReason]
    UNKNOWN_SETTING: UserSettingsChangeFailure.FailureReason
    SETTING_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    setting: UserSettingsChangeFailure.UserSetting
    reason: UserSettingsChangeFailure.FailureReason
    def __init__(self, setting: _Optional[_Union[UserSettingsChangeFailure.UserSetting, str]] = ..., reason: _Optional[_Union[UserSettingsChangeFailure.FailureReason, str]] = ...) -> None: ...

class App(_message.Message):
    __slots__ = ("package_name", "version_code", "version_name", "title", "installed_timestamp_ms", "last_launched_timestamp_ms", "application_id", "icon", "category", "is_system_app", "default_screen_orientation", "mouse_input_mode", "aspect_ratio_limit", "config_changes", "primary_cpu_abi", "installation_size_bytes", "installer_package_name")
    class ScreenOrientation(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        UNSPECIFIED: _ClassVar[App.ScreenOrientation]
        LANDSCAPE: _ClassVar[App.ScreenOrientation]
        PORTRAIT: _ClassVar[App.ScreenOrientation]
        USER: _ClassVar[App.ScreenOrientation]
        BEHIND: _ClassVar[App.ScreenOrientation]
        SENSOR: _ClassVar[App.ScreenOrientation]
        NOSENSOR: _ClassVar[App.ScreenOrientation]
        SENSOR_LANDSCAPE: _ClassVar[App.ScreenOrientation]
        SENSOR_PORTRAIT: _ClassVar[App.ScreenOrientation]
        REVERSE_LANDSCAPE: _ClassVar[App.ScreenOrientation]
        REVERSE_PORTRAIT: _ClassVar[App.ScreenOrientation]
        FULL_SENSOR: _ClassVar[App.ScreenOrientation]
        USER_LANDSCAPE: _ClassVar[App.ScreenOrientation]
        USER_PORTRAIT: _ClassVar[App.ScreenOrientation]
        FULL_USER: _ClassVar[App.ScreenOrientation]
        LOCKED: _ClassVar[App.ScreenOrientation]
    UNSPECIFIED: App.ScreenOrientation
    LANDSCAPE: App.ScreenOrientation
    PORTRAIT: App.ScreenOrientation
    USER: App.ScreenOrientation
    BEHIND: App.ScreenOrientation
    SENSOR: App.ScreenOrientation
    NOSENSOR: App.ScreenOrientation
    SENSOR_LANDSCAPE: App.ScreenOrientation
    SENSOR_PORTRAIT: App.ScreenOrientation
    REVERSE_LANDSCAPE: App.ScreenOrientation
    REVERSE_PORTRAIT: App.ScreenOrientation
    FULL_SENSOR: App.ScreenOrientation
    USER_LANDSCAPE: App.ScreenOrientation
    USER_PORTRAIT: App.ScreenOrientation
    FULL_USER: App.ScreenOrientation
    LOCKED: App.ScreenOrientation
    class MouseInputMode(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        MODE_UNKNOWN: _ClassVar[App.MouseInputMode]
        MODE_TOUCHSCREEN: _ClassVar[App.MouseInputMode]
        MODE_RELATIVE: _ClassVar[App.MouseInputMode]
        MODE_KIWI: _ClassVar[App.MouseInputMode]
    MODE_UNKNOWN: App.MouseInputMode
    MODE_TOUCHSCREEN: App.MouseInputMode
    MODE_RELATIVE: App.MouseInputMode
    MODE_KIWI: App.MouseInputMode
    class AspectRatioLimit(_message.Message):
        __slots__ = ("min", "max")
        MIN_FIELD_NUMBER: _ClassVar[int]
        MAX_FIELD_NUMBER: _ClassVar[int]
        min: float
        max: float
        def __init__(self, min: _Optional[float] = ..., max: _Optional[float] = ...) -> None: ...
    class ConfigChanges(_message.Message):
        __slots__ = ("display_density", "screen_size")
        DISPLAY_DENSITY_FIELD_NUMBER: _ClassVar[int]
        SCREEN_SIZE_FIELD_NUMBER: _ClassVar[int]
        display_density: bool
        screen_size: bool
        def __init__(self, display_density: _Optional[bool] = ..., screen_size: _Optional[bool] = ...) -> None: ...
    PACKAGE_NAME_FIELD_NUMBER: _ClassVar[int]
    VERSION_CODE_FIELD_NUMBER: _ClassVar[int]
    VERSION_NAME_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    INSTALLED_TIMESTAMP_MS_FIELD_NUMBER: _ClassVar[int]
    LAST_LAUNCHED_TIMESTAMP_MS_FIELD_NUMBER: _ClassVar[int]
    APPLICATION_ID_FIELD_NUMBER: _ClassVar[int]
    ICON_FIELD_NUMBER: _ClassVar[int]
    CATEGORY_FIELD_NUMBER: _ClassVar[int]
    IS_SYSTEM_APP_FIELD_NUMBER: _ClassVar[int]
    DEFAULT_SCREEN_ORIENTATION_FIELD_NUMBER: _ClassVar[int]
    MOUSE_INPUT_MODE_FIELD_NUMBER: _ClassVar[int]
    ASPECT_RATIO_LIMIT_FIELD_NUMBER: _ClassVar[int]
    CONFIG_CHANGES_FIELD_NUMBER: _ClassVar[int]
    PRIMARY_CPU_ABI_FIELD_NUMBER: _ClassVar[int]
    INSTALLATION_SIZE_BYTES_FIELD_NUMBER: _ClassVar[int]
    INSTALLER_PACKAGE_NAME_FIELD_NUMBER: _ClassVar[int]
    package_name: str
    version_code: int
    version_name: str
    title: str
    installed_timestamp_ms: int
    last_launched_timestamp_ms: int
    application_id: str
    icon: bytes
    category: int
    is_system_app: bool
    default_screen_orientation: App.ScreenOrientation
    mouse_input_mode: App.MouseInputMode
    aspect_ratio_limit: App.AspectRatioLimit
    config_changes: App.ConfigChanges
    primary_cpu_abi: str
    installation_size_bytes: int
    installer_package_name: str
    def __init__(self, package_name: _Optional[str] = ..., version_code: _Optional[int] = ..., version_name: _Optional[str] = ..., title: _Optional[str] = ..., installed_timestamp_ms: _Optional[int] = ..., last_launched_timestamp_ms: _Optional[int] = ..., application_id: _Optional[str] = ..., icon: _Optional[bytes] = ..., category: _Optional[int] = ..., is_system_app: _Optional[bool] = ..., default_screen_orientation: _Optional[_Union[App.ScreenOrientation, str]] = ..., mouse_input_mode: _Optional[_Union[App.MouseInputMode, str]] = ..., aspect_ratio_limit: _Optional[_Union[App.AspectRatioLimit, _Mapping]] = ..., config_changes: _Optional[_Union[App.ConfigChanges, _Mapping]] = ..., primary_cpu_abi: _Optional[str] = ..., installation_size_bytes: _Optional[int] = ..., installer_package_name: _Optional[str] = ...) -> None: ...

class AndroidTask(_message.Message):
    __slots__ = ("package_name", "is_foreground", "pids", "process_infos", "stopping_details")
    PACKAGE_NAME_FIELD_NUMBER: _ClassVar[int]
    IS_FOREGROUND_FIELD_NUMBER: _ClassVar[int]
    PIDS_FIELD_NUMBER: _ClassVar[int]
    PROCESS_INFOS_FIELD_NUMBER: _ClassVar[int]
    STOPPING_DETAILS_FIELD_NUMBER: _ClassVar[int]
    package_name: str
    is_foreground: bool
    pids: _containers.RepeatedScalarFieldContainer[int]
    process_infos: _containers.RepeatedCompositeFieldContainer[ProcessInfo]
    stopping_details: AppStoppingDetails
    def __init__(self, package_name: _Optional[str] = ..., is_foreground: _Optional[bool] = ..., pids: _Optional[_Iterable[int]] = ..., process_infos: _Optional[_Iterable[_Union[ProcessInfo, _Mapping]]] = ..., stopping_details: _Optional[_Union[AppStoppingDetails, _Mapping]] = ...) -> None: ...

class AppStoppingDetails(_message.Message):
    __slots__ = ("reason",)
    class AppExitReason(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        APP_EXIT_REASON_UNKNOWN: _ClassVar[AppStoppingDetails.AppExitReason]
        APP_EXIT_REASON_NATIVE_CRASH: _ClassVar[AppStoppingDetails.AppExitReason]
        APP_EXIT_REASON_CRASH: _ClassVar[AppStoppingDetails.AppExitReason]
        APP_EXIT_REASON_FREEZE: _ClassVar[AppStoppingDetails.AppExitReason]
        APP_EXIT_REASON_DEPENDENCY_DIED: _ClassVar[AppStoppingDetails.AppExitReason]
        APP_EXIT_REASON_SELF: _ClassVar[AppStoppingDetails.AppExitReason]
        APP_EXIT_REASON_LOW_MEMORY: _ClassVar[AppStoppingDetails.AppExitReason]
        APP_EXIT_REASON_SIGNAL: _ClassVar[AppStoppingDetails.AppExitReason]
        APP_EXIT_REASON_USER_REQUESTED: _ClassVar[AppStoppingDetails.AppExitReason]
    APP_EXIT_REASON_UNKNOWN: AppStoppingDetails.AppExitReason
    APP_EXIT_REASON_NATIVE_CRASH: AppStoppingDetails.AppExitReason
    APP_EXIT_REASON_CRASH: AppStoppingDetails.AppExitReason
    APP_EXIT_REASON_FREEZE: AppStoppingDetails.AppExitReason
    APP_EXIT_REASON_DEPENDENCY_DIED: AppStoppingDetails.AppExitReason
    APP_EXIT_REASON_SELF: AppStoppingDetails.AppExitReason
    APP_EXIT_REASON_LOW_MEMORY: AppStoppingDetails.AppExitReason
    APP_EXIT_REASON_SIGNAL: AppStoppingDetails.AppExitReason
    APP_EXIT_REASON_USER_REQUESTED: AppStoppingDetails.AppExitReason
    REASON_FIELD_NUMBER: _ClassVar[int]
    reason: AppStoppingDetails.AppExitReason
    def __init__(self, reason: _Optional[_Union[AppStoppingDetails.AppExitReason, str]] = ...) -> None: ...

class ProcessInfo(_message.Message):
    __slots__ = ("pid", "name")
    PID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    pid: int
    name: str
    def __init__(self, pid: _Optional[int] = ..., name: _Optional[str] = ...) -> None: ...

class AndroidInstallSession(_message.Message):
    __slots__ = ("package_name", "started_timestamp_ms", "download_size_bytes", "pending", "downloading", "installing", "finished", "canceling", "installer_package_name", "install_queue_status", "auto_triggered")
    class InstallQueueStatus(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        UNKNOWN: _ClassVar[AndroidInstallSession.InstallQueueStatus]
        DOWNLOAD_PENDING: _ClassVar[AndroidInstallSession.InstallQueueStatus]
        DOWNLOADING: _ClassVar[AndroidInstallSession.InstallQueueStatus]
        DOWNLOAD_CANCELLED: _ClassVar[AndroidInstallSession.InstallQueueStatus]
        DOWNLOAD_ERROR: _ClassVar[AndroidInstallSession.InstallQueueStatus]
        INSTALLING: _ClassVar[AndroidInstallSession.InstallQueueStatus]
        INSTALL_ERROR: _ClassVar[AndroidInstallSession.InstallQueueStatus]
        INSTALLED: _ClassVar[AndroidInstallSession.InstallQueueStatus]
        UNINSTALLING: _ClassVar[AndroidInstallSession.InstallQueueStatus]
        UNINSTALLED: _ClassVar[AndroidInstallSession.InstallQueueStatus]
        UNINSTALL_ERROR: _ClassVar[AndroidInstallSession.InstallQueueStatus]
        INSTALL_SKIPPED: _ClassVar[AndroidInstallSession.InstallQueueStatus]
        SCHEDULED: _ClassVar[AndroidInstallSession.InstallQueueStatus]
        AWAITING_INSTALLATION: _ClassVar[AndroidInstallSession.InstallQueueStatus]
        POST_DOWNLOADING: _ClassVar[AndroidInstallSession.InstallQueueStatus]
        CANCELLING: _ClassVar[AndroidInstallSession.InstallQueueStatus]
    UNKNOWN: AndroidInstallSession.InstallQueueStatus
    DOWNLOAD_PENDING: AndroidInstallSession.InstallQueueStatus
    DOWNLOADING: AndroidInstallSession.InstallQueueStatus
    DOWNLOAD_CANCELLED: AndroidInstallSession.InstallQueueStatus
    DOWNLOAD_ERROR: AndroidInstallSession.InstallQueueStatus
    INSTALLING: AndroidInstallSession.InstallQueueStatus
    INSTALL_ERROR: AndroidInstallSession.InstallQueueStatus
    INSTALLED: AndroidInstallSession.InstallQueueStatus
    UNINSTALLING: AndroidInstallSession.InstallQueueStatus
    UNINSTALLED: AndroidInstallSession.InstallQueueStatus
    UNINSTALL_ERROR: AndroidInstallSession.InstallQueueStatus
    INSTALL_SKIPPED: AndroidInstallSession.InstallQueueStatus
    SCHEDULED: AndroidInstallSession.InstallQueueStatus
    AWAITING_INSTALLATION: AndroidInstallSession.InstallQueueStatus
    POST_DOWNLOADING: AndroidInstallSession.InstallQueueStatus
    CANCELLING: AndroidInstallSession.InstallQueueStatus
    class Pending(_message.Message):
        __slots__ = ()
        def __init__(self) -> None: ...
    class Downloading(_message.Message):
        __slots__ = ("progress_percentage", "finished_bytes", "total_bytes")
        PROGRESS_PERCENTAGE_FIELD_NUMBER: _ClassVar[int]
        FINISHED_BYTES_FIELD_NUMBER: _ClassVar[int]
        TOTAL_BYTES_FIELD_NUMBER: _ClassVar[int]
        progress_percentage: int
        finished_bytes: int
        total_bytes: int
        def __init__(self, progress_percentage: _Optional[int] = ..., finished_bytes: _Optional[int] = ..., total_bytes: _Optional[int] = ...) -> None: ...
    class Installing(_message.Message):
        __slots__ = ()
        def __init__(self) -> None: ...
    class Canceling(_message.Message):
        __slots__ = ()
        def __init__(self) -> None: ...
    class Finished(_message.Message):
        __slots__ = ("timestamp_ms", "result")
        class Result(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
            __slots__ = ()
            UNKNOWN: _ClassVar[AndroidInstallSession.Finished.Result]
            FAILED: _ClassVar[AndroidInstallSession.Finished.Result]
            COMPLETED: _ClassVar[AndroidInstallSession.Finished.Result]
            FAILED_TRY_AGAIN_LATER: _ClassVar[AndroidInstallSession.Finished.Result]
            FAILED_PRECONDITION: _ClassVar[AndroidInstallSession.Finished.Result]
            FAILED_API_DISABLED: _ClassVar[AndroidInstallSession.Finished.Result]
            FAILED_UNAUTHENTICATED: _ClassVar[AndroidInstallSession.Finished.Result]
            FAILED_INVALID_ACCOUNT_STATE: _ClassVar[AndroidInstallSession.Finished.Result]
            FAILED_ACCOUNT_MISMATCH: _ClassVar[AndroidInstallSession.Finished.Result]
            FAILED_CALLER_VERIFICATION: _ClassVar[AndroidInstallSession.Finished.Result]
            FAILED_DOCUMENT_UNAVAILABLE: _ClassVar[AndroidInstallSession.Finished.Result]
            FAILED_UNABLE_TO_PURCHASE: _ClassVar[AndroidInstallSession.Finished.Result]
            FAILED_ACCOUNT_ERROR: _ClassVar[AndroidInstallSession.Finished.Result]
            FAILED_CALLING_INSTALL_SERVICE: _ClassVar[AndroidInstallSession.Finished.Result]
            FAILED_NULL_RESULT_FROM_INSTALL_SERVICE: _ClassVar[AndroidInstallSession.Finished.Result]
            FAILED_REQUEST_FAILED: _ClassVar[AndroidInstallSession.Finished.Result]
            FAILED_SCHEDULING: _ClassVar[AndroidInstallSession.Finished.Result]
            FAILED_FUTURE_EXCEPTION: _ClassVar[AndroidInstallSession.Finished.Result]
            FAILED_CATCH_ALL_EXCEPTION: _ClassVar[AndroidInstallSession.Finished.Result]
            FAILED_INVALID_ANDROID_ID: _ClassVar[AndroidInstallSession.Finished.Result]
            FAILED_INSTALL_SERVICE_AUTH_ISSUE: _ClassVar[AndroidInstallSession.Finished.Result]
            FAILED_INSTALL_SERVICE_NETWORKING_ISSUE: _ClassVar[AndroidInstallSession.Finished.Result]
            FAILED_DOCUMENT_RESTRICTED: _ClassVar[AndroidInstallSession.Finished.Result]
            FAILED_ACQUISITION_DENIED: _ClassVar[AndroidInstallSession.Finished.Result]
            FAILED_ACQUISITION_TIMEOUT: _ClassVar[AndroidInstallSession.Finished.Result]
        UNKNOWN: AndroidInstallSession.Finished.Result
        FAILED: AndroidInstallSession.Finished.Result
        COMPLETED: AndroidInstallSession.Finished.Result
        FAILED_TRY_AGAIN_LATER: AndroidInstallSession.Finished.Result
        FAILED_PRECONDITION: AndroidInstallSession.Finished.Result
        FAILED_API_DISABLED: AndroidInstallSession.Finished.Result
        FAILED_UNAUTHENTICATED: AndroidInstallSession.Finished.Result
        FAILED_INVALID_ACCOUNT_STATE: AndroidInstallSession.Finished.Result
        FAILED_ACCOUNT_MISMATCH: AndroidInstallSession.Finished.Result
        FAILED_CALLER_VERIFICATION: AndroidInstallSession.Finished.Result
        FAILED_DOCUMENT_UNAVAILABLE: AndroidInstallSession.Finished.Result
        FAILED_UNABLE_TO_PURCHASE: AndroidInstallSession.Finished.Result
        FAILED_ACCOUNT_ERROR: AndroidInstallSession.Finished.Result
        FAILED_CALLING_INSTALL_SERVICE: AndroidInstallSession.Finished.Result
        FAILED_NULL_RESULT_FROM_INSTALL_SERVICE: AndroidInstallSession.Finished.Result
        FAILED_REQUEST_FAILED: AndroidInstallSession.Finished.Result
        FAILED_SCHEDULING: AndroidInstallSession.Finished.Result
        FAILED_FUTURE_EXCEPTION: AndroidInstallSession.Finished.Result
        FAILED_CATCH_ALL_EXCEPTION: AndroidInstallSession.Finished.Result
        FAILED_INVALID_ANDROID_ID: AndroidInstallSession.Finished.Result
        FAILED_INSTALL_SERVICE_AUTH_ISSUE: AndroidInstallSession.Finished.Result
        FAILED_INSTALL_SERVICE_NETWORKING_ISSUE: AndroidInstallSession.Finished.Result
        FAILED_DOCUMENT_RESTRICTED: AndroidInstallSession.Finished.Result
        FAILED_ACQUISITION_DENIED: AndroidInstallSession.Finished.Result
        FAILED_ACQUISITION_TIMEOUT: AndroidInstallSession.Finished.Result
        TIMESTAMP_MS_FIELD_NUMBER: _ClassVar[int]
        RESULT_FIELD_NUMBER: _ClassVar[int]
        timestamp_ms: int
        result: AndroidInstallSession.Finished.Result
        def __init__(self, timestamp_ms: _Optional[int] = ..., result: _Optional[_Union[AndroidInstallSession.Finished.Result, str]] = ...) -> None: ...
    PACKAGE_NAME_FIELD_NUMBER: _ClassVar[int]
    STARTED_TIMESTAMP_MS_FIELD_NUMBER: _ClassVar[int]
    DOWNLOAD_SIZE_BYTES_FIELD_NUMBER: _ClassVar[int]
    PENDING_FIELD_NUMBER: _ClassVar[int]
    DOWNLOADING_FIELD_NUMBER: _ClassVar[int]
    INSTALLING_FIELD_NUMBER: _ClassVar[int]
    FINISHED_FIELD_NUMBER: _ClassVar[int]
    CANCELING_FIELD_NUMBER: _ClassVar[int]
    INSTALLER_PACKAGE_NAME_FIELD_NUMBER: _ClassVar[int]
    INSTALL_QUEUE_STATUS_FIELD_NUMBER: _ClassVar[int]
    AUTO_TRIGGERED_FIELD_NUMBER: _ClassVar[int]
    package_name: str
    started_timestamp_ms: int
    download_size_bytes: int
    pending: AndroidInstallSession.Pending
    downloading: AndroidInstallSession.Downloading
    installing: AndroidInstallSession.Installing
    finished: AndroidInstallSession.Finished
    canceling: AndroidInstallSession.Canceling
    installer_package_name: str
    install_queue_status: AndroidInstallSession.InstallQueueStatus
    auto_triggered: bool
    def __init__(self, package_name: _Optional[str] = ..., started_timestamp_ms: _Optional[int] = ..., download_size_bytes: _Optional[int] = ..., pending: _Optional[_Union[AndroidInstallSession.Pending, _Mapping]] = ..., downloading: _Optional[_Union[AndroidInstallSession.Downloading, _Mapping]] = ..., installing: _Optional[_Union[AndroidInstallSession.Installing, _Mapping]] = ..., finished: _Optional[_Union[AndroidInstallSession.Finished, _Mapping]] = ..., canceling: _Optional[_Union[AndroidInstallSession.Canceling, _Mapping]] = ..., installer_package_name: _Optional[str] = ..., install_queue_status: _Optional[_Union[AndroidInstallSession.InstallQueueStatus, str]] = ..., auto_triggered: _Optional[bool] = ...) -> None: ...

class AndroidUninstallSession(_message.Message):
    __slots__ = ("package_name", "uninstalling", "finished")
    class Uninstalling(_message.Message):
        __slots__ = ()
        def __init__(self) -> None: ...
    class Finished(_message.Message):
        __slots__ = ("timestamp_ms", "result")
        class Result(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
            __slots__ = ()
            UNKNOWN: _ClassVar[AndroidUninstallSession.Finished.Result]
            COMPLETED: _ClassVar[AndroidUninstallSession.Finished.Result]
            FAILED: _ClassVar[AndroidUninstallSession.Finished.Result]
            FAILED_UNAVAILABLE: _ClassVar[AndroidUninstallSession.Finished.Result]
            FAILED_REFUSED: _ClassVar[AndroidUninstallSession.Finished.Result]
        UNKNOWN: AndroidUninstallSession.Finished.Result
        COMPLETED: AndroidUninstallSession.Finished.Result
        FAILED: AndroidUninstallSession.Finished.Result
        FAILED_UNAVAILABLE: AndroidUninstallSession.Finished.Result
        FAILED_REFUSED: AndroidUninstallSession.Finished.Result
        TIMESTAMP_MS_FIELD_NUMBER: _ClassVar[int]
        RESULT_FIELD_NUMBER: _ClassVar[int]
        timestamp_ms: int
        result: AndroidUninstallSession.Finished.Result
        def __init__(self, timestamp_ms: _Optional[int] = ..., result: _Optional[_Union[AndroidUninstallSession.Finished.Result, str]] = ...) -> None: ...
    PACKAGE_NAME_FIELD_NUMBER: _ClassVar[int]
    UNINSTALLING_FIELD_NUMBER: _ClassVar[int]
    FINISHED_FIELD_NUMBER: _ClassVar[int]
    package_name: str
    uninstalling: AndroidUninstallSession.Uninstalling
    finished: AndroidUninstallSession.Finished
    def __init__(self, package_name: _Optional[str] = ..., uninstalling: _Optional[_Union[AndroidUninstallSession.Uninstalling, _Mapping]] = ..., finished: _Optional[_Union[AndroidUninstallSession.Finished, _Mapping]] = ...) -> None: ...

class PhoneskyReadinessState(_message.Message):
    __slots__ = ("blocking_reasons", "battlestar_consistency_token", "device_id")
    class BlockingReason(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        UNKNOWN: _ClassVar[PhoneskyReadinessState.BlockingReason]
        NO_DEVICE_ID: _ClassVar[PhoneskyReadinessState.BlockingReason]
        MISSING_CONSISTENCY_TOKEN: _ClassVar[PhoneskyReadinessState.BlockingReason]
    UNKNOWN: PhoneskyReadinessState.BlockingReason
    NO_DEVICE_ID: PhoneskyReadinessState.BlockingReason
    MISSING_CONSISTENCY_TOKEN: PhoneskyReadinessState.BlockingReason
    BLOCKING_REASONS_FIELD_NUMBER: _ClassVar[int]
    BATTLESTAR_CONSISTENCY_TOKEN_FIELD_NUMBER: _ClassVar[int]
    DEVICE_ID_FIELD_NUMBER: _ClassVar[int]
    blocking_reasons: _containers.RepeatedScalarFieldContainer[PhoneskyReadinessState.BlockingReason]
    battlestar_consistency_token: str
    device_id: int
    def __init__(self, blocking_reasons: _Optional[_Iterable[_Union[PhoneskyReadinessState.BlockingReason, str]]] = ..., battlestar_consistency_token: _Optional[str] = ..., device_id: _Optional[int] = ...) -> None: ...

class CompleteOnboardingRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class RestartClientRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class KiwiVmDisplayState(_message.Message):
    __slots__ = ("host_display_id", "display_ratio", "input_state", "window_state", "last_window_event", "hmonitor", "vsync_state", "sidebar_state", "window_handle")
    class DisplayRatio(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        DISPLAY_RATIO_UNKNOWN: _ClassVar[KiwiVmDisplayState.DisplayRatio]
        LANDSCAPE_16_9: _ClassVar[KiwiVmDisplayState.DisplayRatio]
        LANDSCAPE_16_10: _ClassVar[KiwiVmDisplayState.DisplayRatio]
        LANDSCAPE_3_2: _ClassVar[KiwiVmDisplayState.DisplayRatio]
        PORTRAIT_9_16: _ClassVar[KiwiVmDisplayState.DisplayRatio]
        LANDSCAPE_21_9: _ClassVar[KiwiVmDisplayState.DisplayRatio]
    DISPLAY_RATIO_UNKNOWN: KiwiVmDisplayState.DisplayRatio
    LANDSCAPE_16_9: KiwiVmDisplayState.DisplayRatio
    LANDSCAPE_16_10: KiwiVmDisplayState.DisplayRatio
    LANDSCAPE_3_2: KiwiVmDisplayState.DisplayRatio
    PORTRAIT_9_16: KiwiVmDisplayState.DisplayRatio
    LANDSCAPE_21_9: KiwiVmDisplayState.DisplayRatio
    class InputState(_message.Message):
        __slots__ = ("mouse_input_mode",)
        MOUSE_INPUT_MODE_FIELD_NUMBER: _ClassVar[int]
        mouse_input_mode: App.MouseInputMode
        def __init__(self, mouse_input_mode: _Optional[_Union[App.MouseInputMode, str]] = ...) -> None: ...
    class WindowEvent(_message.Message):
        __slots__ = ("event_code", "report_timestamp_ms")
        class EventCode(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
            __slots__ = ()
            UNSPECIFIED: _ClassVar[KiwiVmDisplayState.WindowEvent.EventCode]
            DISPLAY_SETTINGS_CHANGE: _ClassVar[KiwiVmDisplayState.WindowEvent.EventCode]
        UNSPECIFIED: KiwiVmDisplayState.WindowEvent.EventCode
        DISPLAY_SETTINGS_CHANGE: KiwiVmDisplayState.WindowEvent.EventCode
        EVENT_CODE_FIELD_NUMBER: _ClassVar[int]
        REPORT_TIMESTAMP_MS_FIELD_NUMBER: _ClassVar[int]
        event_code: KiwiVmDisplayState.WindowEvent.EventCode
        report_timestamp_ms: int
        def __init__(self, event_code: _Optional[_Union[KiwiVmDisplayState.WindowEvent.EventCode, str]] = ..., report_timestamp_ms: _Optional[int] = ...) -> None: ...
    HOST_DISPLAY_ID_FIELD_NUMBER: _ClassVar[int]
    DISPLAY_RATIO_FIELD_NUMBER: _ClassVar[int]
    INPUT_STATE_FIELD_NUMBER: _ClassVar[int]
    WINDOW_STATE_FIELD_NUMBER: _ClassVar[int]
    LAST_WINDOW_EVENT_FIELD_NUMBER: _ClassVar[int]
    HMONITOR_FIELD_NUMBER: _ClassVar[int]
    VSYNC_STATE_FIELD_NUMBER: _ClassVar[int]
    SIDEBAR_STATE_FIELD_NUMBER: _ClassVar[int]
    WINDOW_HANDLE_FIELD_NUMBER: _ClassVar[int]
    host_display_id: int
    display_ratio: KiwiVmDisplayState.DisplayRatio
    input_state: KiwiVmDisplayState.InputState
    window_state: WindowState
    last_window_event: KiwiVmDisplayState.WindowEvent
    hmonitor: int
    vsync_state: VsyncState
    sidebar_state: SidebarState
    window_handle: int
    def __init__(self, host_display_id: _Optional[int] = ..., display_ratio: _Optional[_Union[KiwiVmDisplayState.DisplayRatio, str]] = ..., input_state: _Optional[_Union[KiwiVmDisplayState.InputState, _Mapping]] = ..., window_state: _Optional[_Union[WindowState, _Mapping]] = ..., last_window_event: _Optional[_Union[KiwiVmDisplayState.WindowEvent, _Mapping]] = ..., hmonitor: _Optional[int] = ..., vsync_state: _Optional[_Union[VsyncState, _Mapping]] = ..., sidebar_state: _Optional[_Union[SidebarState, _Mapping]] = ..., window_handle: _Optional[int] = ...) -> None: ...

class AudioSessionState(_message.Message):
    __slots__ = ("process_id", "session_connection_state", "audio_client_guid", "card_index")
    class ConnectionState(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        UNKNOWN: _ClassVar[AudioSessionState.ConnectionState]
        DISCONNECTED: _ClassVar[AudioSessionState.ConnectionState]
        CONNECTED: _ClassVar[AudioSessionState.ConnectionState]
    UNKNOWN: AudioSessionState.ConnectionState
    DISCONNECTED: AudioSessionState.ConnectionState
    CONNECTED: AudioSessionState.ConnectionState
    PROCESS_ID_FIELD_NUMBER: _ClassVar[int]
    SESSION_CONNECTION_STATE_FIELD_NUMBER: _ClassVar[int]
    AUDIO_CLIENT_GUID_FIELD_NUMBER: _ClassVar[int]
    CARD_INDEX_FIELD_NUMBER: _ClassVar[int]
    process_id: int
    session_connection_state: AudioSessionState.ConnectionState
    audio_client_guid: str
    card_index: int
    def __init__(self, process_id: _Optional[int] = ..., session_connection_state: _Optional[_Union[AudioSessionState.ConnectionState, str]] = ..., audio_client_guid: _Optional[str] = ..., card_index: _Optional[int] = ...) -> None: ...

class KiwiVmAudioStates(_message.Message):
    __slots__ = ("audio_session_states",)
    AUDIO_SESSION_STATES_FIELD_NUMBER: _ClassVar[int]
    audio_session_states: _containers.RepeatedCompositeFieldContainer[AudioSessionState]
    def __init__(self, audio_session_states: _Optional[_Iterable[_Union[AudioSessionState, _Mapping]]] = ...) -> None: ...

class KiwiVmState(_message.Message):
    __slots__ = ("display_ratio", "input_state", "initial_guest_display_size", "audio_state", "window_state", "gpu_device", "recommended_guest_display_density", "last_window_event", "memory_state", "last_memory_allocation_event", "audio_session_state", "vsync_state", "cursor_type", "sidebar_state")
    class DisplayRatio(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        DISPLAY_RATIO_UNKNOWN: _ClassVar[KiwiVmState.DisplayRatio]
        LANDSCAPE_16_9: _ClassVar[KiwiVmState.DisplayRatio]
        LANDSCAPE_16_10: _ClassVar[KiwiVmState.DisplayRatio]
        LANDSCAPE_3_2: _ClassVar[KiwiVmState.DisplayRatio]
        PORTRAIT_9_16: _ClassVar[KiwiVmState.DisplayRatio]
        LANDSCAPE_21_9: _ClassVar[KiwiVmState.DisplayRatio]
    DISPLAY_RATIO_UNKNOWN: KiwiVmState.DisplayRatio
    LANDSCAPE_16_9: KiwiVmState.DisplayRatio
    LANDSCAPE_16_10: KiwiVmState.DisplayRatio
    LANDSCAPE_3_2: KiwiVmState.DisplayRatio
    PORTRAIT_9_16: KiwiVmState.DisplayRatio
    LANDSCAPE_21_9: KiwiVmState.DisplayRatio
    class InputState(_message.Message):
        __slots__ = ("mouse_input_mode", "keyboard_layout_id")
        MOUSE_INPUT_MODE_FIELD_NUMBER: _ClassVar[int]
        KEYBOARD_LAYOUT_ID_FIELD_NUMBER: _ClassVar[int]
        mouse_input_mode: App.MouseInputMode
        keyboard_layout_id: int
        def __init__(self, mouse_input_mode: _Optional[_Union[App.MouseInputMode, str]] = ..., keyboard_layout_id: _Optional[int] = ...) -> None: ...
    class AudioState(_message.Message):
        __slots__ = ("is_mute",)
        IS_MUTE_FIELD_NUMBER: _ClassVar[int]
        is_mute: bool
        def __init__(self, is_mute: _Optional[bool] = ...) -> None: ...
    class GpuDevice(_message.Message):
        __slots__ = ("device_description",)
        DEVICE_DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
        device_description: str
        def __init__(self, device_description: _Optional[str] = ...) -> None: ...
    class GuestDisplayDensity(_message.Message):
        __slots__ = ("static_dpi", "dynamic_dpi")
        class StaticDpi(_message.Message):
            __slots__ = ("resolution", "landscape_mode_dpi", "portrait_mode_dpi")
            RESOLUTION_FIELD_NUMBER: _ClassVar[int]
            LANDSCAPE_MODE_DPI_FIELD_NUMBER: _ClassVar[int]
            PORTRAIT_MODE_DPI_FIELD_NUMBER: _ClassVar[int]
            resolution: int
            landscape_mode_dpi: int
            portrait_mode_dpi: int
            def __init__(self, resolution: _Optional[int] = ..., landscape_mode_dpi: _Optional[int] = ..., portrait_mode_dpi: _Optional[int] = ...) -> None: ...
        STATIC_DPI_FIELD_NUMBER: _ClassVar[int]
        DYNAMIC_DPI_FIELD_NUMBER: _ClassVar[int]
        static_dpi: _containers.RepeatedCompositeFieldContainer[KiwiVmState.GuestDisplayDensity.StaticDpi]
        dynamic_dpi: int
        def __init__(self, static_dpi: _Optional[_Iterable[_Union[KiwiVmState.GuestDisplayDensity.StaticDpi, _Mapping]]] = ..., dynamic_dpi: _Optional[int] = ...) -> None: ...
    class WindowEvent(_message.Message):
        __slots__ = ("event_code", "report_timestamp_ms")
        class EventCode(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
            __slots__ = ()
            UNSPECIFIED: _ClassVar[KiwiVmState.WindowEvent.EventCode]
            DISPLAY_SETTINGS_CHANGE: _ClassVar[KiwiVmState.WindowEvent.EventCode]
        UNSPECIFIED: KiwiVmState.WindowEvent.EventCode
        DISPLAY_SETTINGS_CHANGE: KiwiVmState.WindowEvent.EventCode
        EVENT_CODE_FIELD_NUMBER: _ClassVar[int]
        REPORT_TIMESTAMP_MS_FIELD_NUMBER: _ClassVar[int]
        event_code: KiwiVmState.WindowEvent.EventCode
        report_timestamp_ms: int
        def __init__(self, event_code: _Optional[_Union[KiwiVmState.WindowEvent.EventCode, str]] = ..., report_timestamp_ms: _Optional[int] = ...) -> None: ...
    class MemoryState(_message.Message):
        __slots__ = ("vm_memory_size_mb", "report_timestamp_ms", "guest_memory_size_mb")
        VM_MEMORY_SIZE_MB_FIELD_NUMBER: _ClassVar[int]
        REPORT_TIMESTAMP_MS_FIELD_NUMBER: _ClassVar[int]
        GUEST_MEMORY_SIZE_MB_FIELD_NUMBER: _ClassVar[int]
        vm_memory_size_mb: int
        report_timestamp_ms: int
        guest_memory_size_mb: int
        def __init__(self, vm_memory_size_mb: _Optional[int] = ..., report_timestamp_ms: _Optional[int] = ..., guest_memory_size_mb: _Optional[int] = ...) -> None: ...
    class MemoryAllocationEvent(_message.Message):
        __slots__ = ("requested_vm_memory_size_mb", "allocation_result", "report_timestamp_ms")
        class AllocationResult(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
            __slots__ = ()
            UNSPECIFIED: _ClassVar[KiwiVmState.MemoryAllocationEvent.AllocationResult]
            SUCCESS: _ClassVar[KiwiVmState.MemoryAllocationEvent.AllocationResult]
            FAILED: _ClassVar[KiwiVmState.MemoryAllocationEvent.AllocationResult]
        UNSPECIFIED: KiwiVmState.MemoryAllocationEvent.AllocationResult
        SUCCESS: KiwiVmState.MemoryAllocationEvent.AllocationResult
        FAILED: KiwiVmState.MemoryAllocationEvent.AllocationResult
        REQUESTED_VM_MEMORY_SIZE_MB_FIELD_NUMBER: _ClassVar[int]
        ALLOCATION_RESULT_FIELD_NUMBER: _ClassVar[int]
        REPORT_TIMESTAMP_MS_FIELD_NUMBER: _ClassVar[int]
        requested_vm_memory_size_mb: int
        allocation_result: KiwiVmState.MemoryAllocationEvent.AllocationResult
        report_timestamp_ms: int
        def __init__(self, requested_vm_memory_size_mb: _Optional[int] = ..., allocation_result: _Optional[_Union[KiwiVmState.MemoryAllocationEvent.AllocationResult, str]] = ..., report_timestamp_ms: _Optional[int] = ...) -> None: ...
    class AudioSessionState(_message.Message):
        __slots__ = ("process_id", "session_connection_state")
        class ConnectionState(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
            __slots__ = ()
            UNKNOWN: _ClassVar[KiwiVmState.AudioSessionState.ConnectionState]
            DISCONNECTED: _ClassVar[KiwiVmState.AudioSessionState.ConnectionState]
            MAYBE_CONNECTED: _ClassVar[KiwiVmState.AudioSessionState.ConnectionState]
            CONNECTED: _ClassVar[KiwiVmState.AudioSessionState.ConnectionState]
        UNKNOWN: KiwiVmState.AudioSessionState.ConnectionState
        DISCONNECTED: KiwiVmState.AudioSessionState.ConnectionState
        MAYBE_CONNECTED: KiwiVmState.AudioSessionState.ConnectionState
        CONNECTED: KiwiVmState.AudioSessionState.ConnectionState
        PROCESS_ID_FIELD_NUMBER: _ClassVar[int]
        SESSION_CONNECTION_STATE_FIELD_NUMBER: _ClassVar[int]
        process_id: int
        session_connection_state: KiwiVmState.AudioSessionState.ConnectionState
        def __init__(self, process_id: _Optional[int] = ..., session_connection_state: _Optional[_Union[KiwiVmState.AudioSessionState.ConnectionState, str]] = ...) -> None: ...
    DISPLAY_RATIO_FIELD_NUMBER: _ClassVar[int]
    INPUT_STATE_FIELD_NUMBER: _ClassVar[int]
    INITIAL_GUEST_DISPLAY_SIZE_FIELD_NUMBER: _ClassVar[int]
    AUDIO_STATE_FIELD_NUMBER: _ClassVar[int]
    WINDOW_STATE_FIELD_NUMBER: _ClassVar[int]
    GPU_DEVICE_FIELD_NUMBER: _ClassVar[int]
    RECOMMENDED_GUEST_DISPLAY_DENSITY_FIELD_NUMBER: _ClassVar[int]
    LAST_WINDOW_EVENT_FIELD_NUMBER: _ClassVar[int]
    MEMORY_STATE_FIELD_NUMBER: _ClassVar[int]
    LAST_MEMORY_ALLOCATION_EVENT_FIELD_NUMBER: _ClassVar[int]
    AUDIO_SESSION_STATE_FIELD_NUMBER: _ClassVar[int]
    VSYNC_STATE_FIELD_NUMBER: _ClassVar[int]
    CURSOR_TYPE_FIELD_NUMBER: _ClassVar[int]
    SIDEBAR_STATE_FIELD_NUMBER: _ClassVar[int]
    display_ratio: KiwiVmState.DisplayRatio
    input_state: KiwiVmState.InputState
    initial_guest_display_size: DisplaySize
    audio_state: KiwiVmState.AudioState
    window_state: WindowState
    gpu_device: KiwiVmState.GpuDevice
    recommended_guest_display_density: KiwiVmState.GuestDisplayDensity
    last_window_event: KiwiVmState.WindowEvent
    memory_state: KiwiVmState.MemoryState
    last_memory_allocation_event: KiwiVmState.MemoryAllocationEvent
    audio_session_state: KiwiVmState.AudioSessionState
    vsync_state: VsyncState
    cursor_type: _shared_pb2.CursorType
    sidebar_state: SidebarState
    def __init__(self, display_ratio: _Optional[_Union[KiwiVmState.DisplayRatio, str]] = ..., input_state: _Optional[_Union[KiwiVmState.InputState, _Mapping]] = ..., initial_guest_display_size: _Optional[_Union[DisplaySize, _Mapping]] = ..., audio_state: _Optional[_Union[KiwiVmState.AudioState, _Mapping]] = ..., window_state: _Optional[_Union[WindowState, _Mapping]] = ..., gpu_device: _Optional[_Union[KiwiVmState.GpuDevice, _Mapping]] = ..., recommended_guest_display_density: _Optional[_Union[KiwiVmState.GuestDisplayDensity, _Mapping]] = ..., last_window_event: _Optional[_Union[KiwiVmState.WindowEvent, _Mapping]] = ..., memory_state: _Optional[_Union[KiwiVmState.MemoryState, _Mapping]] = ..., last_memory_allocation_event: _Optional[_Union[KiwiVmState.MemoryAllocationEvent, _Mapping]] = ..., audio_session_state: _Optional[_Union[KiwiVmState.AudioSessionState, _Mapping]] = ..., vsync_state: _Optional[_Union[VsyncState, _Mapping]] = ..., cursor_type: _Optional[_Union[_shared_pb2.CursorType, str]] = ..., sidebar_state: _Optional[_Union[SidebarState, _Mapping]] = ...) -> None: ...

class KiwiVmProcessState(_message.Message):
    __slots__ = ("process_info",)
    class ProcessType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        UNKNOWN_TYPE: _ClassVar[KiwiVmProcessState.ProcessType]
        BROKER: _ClassVar[KiwiVmProcessState.ProcessType]
        BLOCK: _ClassVar[KiwiVmProcessState.ProcessType]
        MAIN: _ClassVar[KiwiVmProcessState.ProcessType]
        METRICS: _ClassVar[KiwiVmProcessState.ProcessType]
        NET: _ClassVar[KiwiVmProcessState.ProcessType]
        SLIRP: _ClassVar[KiwiVmProcessState.ProcessType]
        GPU: _ClassVar[KiwiVmProcessState.ProcessType]
        SND: _ClassVar[KiwiVmProcessState.ProcessType]
        SPU: _ClassVar[KiwiVmProcessState.ProcessType]
    UNKNOWN_TYPE: KiwiVmProcessState.ProcessType
    BROKER: KiwiVmProcessState.ProcessType
    BLOCK: KiwiVmProcessState.ProcessType
    MAIN: KiwiVmProcessState.ProcessType
    METRICS: KiwiVmProcessState.ProcessType
    NET: KiwiVmProcessState.ProcessType
    SLIRP: KiwiVmProcessState.ProcessType
    GPU: KiwiVmProcessState.ProcessType
    SND: KiwiVmProcessState.ProcessType
    SPU: KiwiVmProcessState.ProcessType
    class ProcessState(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        UNKNOWN_STATE: _ClassVar[KiwiVmProcessState.ProcessState]
        HEALTHY: _ClassVar[KiwiVmProcessState.ProcessState]
        DIED: _ClassVar[KiwiVmProcessState.ProcessState]
        EXITED: _ClassVar[KiwiVmProcessState.ProcessState]
    UNKNOWN_STATE: KiwiVmProcessState.ProcessState
    HEALTHY: KiwiVmProcessState.ProcessState
    DIED: KiwiVmProcessState.ProcessState
    EXITED: KiwiVmProcessState.ProcessState
    class ProcessPriority(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        UNKNOWN_PRIORITY: _ClassVar[KiwiVmProcessState.ProcessPriority]
        CRITICAL: _ClassVar[KiwiVmProcessState.ProcessPriority]
        NONCRITICAL: _ClassVar[KiwiVmProcessState.ProcessPriority]
    UNKNOWN_PRIORITY: KiwiVmProcessState.ProcessPriority
    CRITICAL: KiwiVmProcessState.ProcessPriority
    NONCRITICAL: KiwiVmProcessState.ProcessPriority
    class ProcessInfo(_message.Message):
        __slots__ = ("process_id", "process_type", "process_priority", "process_state")
        PROCESS_ID_FIELD_NUMBER: _ClassVar[int]
        PROCESS_TYPE_FIELD_NUMBER: _ClassVar[int]
        PROCESS_PRIORITY_FIELD_NUMBER: _ClassVar[int]
        PROCESS_STATE_FIELD_NUMBER: _ClassVar[int]
        process_id: int
        process_type: KiwiVmProcessState.ProcessType
        process_priority: KiwiVmProcessState.ProcessPriority
        process_state: KiwiVmProcessState.ProcessState
        def __init__(self, process_id: _Optional[int] = ..., process_type: _Optional[_Union[KiwiVmProcessState.ProcessType, str]] = ..., process_priority: _Optional[_Union[KiwiVmProcessState.ProcessPriority, str]] = ..., process_state: _Optional[_Union[KiwiVmProcessState.ProcessState, str]] = ...) -> None: ...
    PROCESS_INFO_FIELD_NUMBER: _ClassVar[int]
    process_info: _containers.RepeatedCompositeFieldContainer[KiwiVmProcessState.ProcessInfo]
    def __init__(self, process_info: _Optional[_Iterable[_Union[KiwiVmProcessState.ProcessInfo, _Mapping]]] = ...) -> None: ...

class ShutdownRequest(_message.Message):
    __slots__ = ("shutdown_reason",)
    SHUTDOWN_REASON_FIELD_NUMBER: _ClassVar[int]
    shutdown_reason: str
    def __init__(self, shutdown_reason: _Optional[str] = ...) -> None: ...

class ClientNavigateRequest(_message.Message):
    __slots__ = ("sign_in", "confirm_account_switch", "home_page", "deep_link", "error_page", "sign_in_opening_browser", "sign_in_finishing")
    class SignIn(_message.Message):
        __slots__ = ()
        def __init__(self) -> None: ...
    class ConfirmAccountSwitch(_message.Message):
        __slots__ = ()
        def __init__(self) -> None: ...
    class HomePage(_message.Message):
        __slots__ = ()
        def __init__(self) -> None: ...
    class DeepLink(_message.Message):
        __slots__ = ("url",)
        URL_FIELD_NUMBER: _ClassVar[int]
        url: str
        def __init__(self, url: _Optional[str] = ...) -> None: ...
    class ErrorPage(_message.Message):
        __slots__ = ("error_code",)
        ERROR_CODE_FIELD_NUMBER: _ClassVar[int]
        error_code: str
        def __init__(self, error_code: _Optional[str] = ...) -> None: ...
    class SignInOpeningBrowser(_message.Message):
        __slots__ = ("url", "is_reauth")
        URL_FIELD_NUMBER: _ClassVar[int]
        IS_REAUTH_FIELD_NUMBER: _ClassVar[int]
        url: str
        is_reauth: bool
        def __init__(self, url: _Optional[str] = ..., is_reauth: _Optional[bool] = ...) -> None: ...
    class SignInFinishing(_message.Message):
        __slots__ = ()
        def __init__(self) -> None: ...
    SIGN_IN_FIELD_NUMBER: _ClassVar[int]
    CONFIRM_ACCOUNT_SWITCH_FIELD_NUMBER: _ClassVar[int]
    HOME_PAGE_FIELD_NUMBER: _ClassVar[int]
    DEEP_LINK_FIELD_NUMBER: _ClassVar[int]
    ERROR_PAGE_FIELD_NUMBER: _ClassVar[int]
    SIGN_IN_OPENING_BROWSER_FIELD_NUMBER: _ClassVar[int]
    SIGN_IN_FINISHING_FIELD_NUMBER: _ClassVar[int]
    sign_in: ClientNavigateRequest.SignIn
    confirm_account_switch: ClientNavigateRequest.ConfirmAccountSwitch
    home_page: ClientNavigateRequest.HomePage
    deep_link: ClientNavigateRequest.DeepLink
    error_page: ClientNavigateRequest.ErrorPage
    sign_in_opening_browser: ClientNavigateRequest.SignInOpeningBrowser
    sign_in_finishing: ClientNavigateRequest.SignInFinishing
    def __init__(self, sign_in: _Optional[_Union[ClientNavigateRequest.SignIn, _Mapping]] = ..., confirm_account_switch: _Optional[_Union[ClientNavigateRequest.ConfirmAccountSwitch, _Mapping]] = ..., home_page: _Optional[_Union[ClientNavigateRequest.HomePage, _Mapping]] = ..., deep_link: _Optional[_Union[ClientNavigateRequest.DeepLink, _Mapping]] = ..., error_page: _Optional[_Union[ClientNavigateRequest.ErrorPage, _Mapping]] = ..., sign_in_opening_browser: _Optional[_Union[ClientNavigateRequest.SignInOpeningBrowser, _Mapping]] = ..., sign_in_finishing: _Optional[_Union[ClientNavigateRequest.SignInFinishing, _Mapping]] = ...) -> None: ...

class GuestNavigateRequest(_message.Message):
    __slots__ = ("play_store", "browser", "email", "url", "user_id")
    class PlayStore(_message.Message):
        __slots__ = ("referrer", "referrer_package")
        REFERRER_FIELD_NUMBER: _ClassVar[int]
        REFERRER_PACKAGE_FIELD_NUMBER: _ClassVar[int]
        referrer: str
        referrer_package: str
        def __init__(self, referrer: _Optional[str] = ..., referrer_package: _Optional[str] = ...) -> None: ...
    class Browser(_message.Message):
        __slots__ = ()
        def __init__(self) -> None: ...
    class Email(_message.Message):
        __slots__ = ()
        def __init__(self) -> None: ...
    PLAY_STORE_FIELD_NUMBER: _ClassVar[int]
    BROWSER_FIELD_NUMBER: _ClassVar[int]
    EMAIL_FIELD_NUMBER: _ClassVar[int]
    URL_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    play_store: GuestNavigateRequest.PlayStore
    browser: GuestNavigateRequest.Browser
    email: GuestNavigateRequest.Email
    url: str
    user_id: _shared_pb2.AndroidUserId
    def __init__(self, play_store: _Optional[_Union[GuestNavigateRequest.PlayStore, _Mapping]] = ..., browser: _Optional[_Union[GuestNavigateRequest.Browser, _Mapping]] = ..., email: _Optional[_Union[GuestNavigateRequest.Email, _Mapping]] = ..., url: _Optional[str] = ..., user_id: _Optional[_Union[_shared_pb2.AndroidUserId, _Mapping]] = ...) -> None: ...

class GuestLogEventsRequest(_message.Message):
    __slots__ = ("guest_log_events", "user_id")
    GUEST_LOG_EVENTS_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    guest_log_events: _containers.RepeatedCompositeFieldContainer[_guest_event_pb2.GuestLogEvent]
    user_id: _shared_pb2.AndroidUserId
    def __init__(self, guest_log_events: _Optional[_Iterable[_Union[_guest_event_pb2.GuestLogEvent, _Mapping]]] = ..., user_id: _Optional[_Union[_shared_pb2.AndroidUserId, _Mapping]] = ...) -> None: ...

class GuestEventsState(_message.Message):
    __slots__ = ("last_guest_crash_timestamp_usec", "tombstone_proto_state", "last_guest_tombstone_timestamp_usec")
    LAST_GUEST_CRASH_TIMESTAMP_USEC_FIELD_NUMBER: _ClassVar[int]
    TOMBSTONE_PROTO_STATE_FIELD_NUMBER: _ClassVar[int]
    LAST_GUEST_TOMBSTONE_TIMESTAMP_USEC_FIELD_NUMBER: _ClassVar[int]
    last_guest_crash_timestamp_usec: int
    tombstone_proto_state: TombstoneProtoState
    last_guest_tombstone_timestamp_usec: int
    def __init__(self, last_guest_crash_timestamp_usec: _Optional[int] = ..., tombstone_proto_state: _Optional[_Union[TombstoneProtoState, str]] = ..., last_guest_tombstone_timestamp_usec: _Optional[int] = ...) -> None: ...

class SetTombstoneProtoStateRequest(_message.Message):
    __slots__ = ("tombstone_proto_state", "reset_guest_crash_timestamp_usec")
    TOMBSTONE_PROTO_STATE_FIELD_NUMBER: _ClassVar[int]
    RESET_GUEST_CRASH_TIMESTAMP_USEC_FIELD_NUMBER: _ClassVar[int]
    tombstone_proto_state: TombstoneProtoState
    reset_guest_crash_timestamp_usec: int
    def __init__(self, tombstone_proto_state: _Optional[_Union[TombstoneProtoState, str]] = ..., reset_guest_crash_timestamp_usec: _Optional[int] = ...) -> None: ...

class ShowWindowRequest(_message.Message):
    __slots__ = ("package_name", "app_title", "display_ratio", "guest_display_size", "vm_window_mode", "app_session_id", "architecture", "window_icon_path", "guest_display_id", "host_display_id", "audio_card_index", "hmonitor", "sidebar_state", "user_profile", "version_name", "version_code")
    PACKAGE_NAME_FIELD_NUMBER: _ClassVar[int]
    APP_TITLE_FIELD_NUMBER: _ClassVar[int]
    DISPLAY_RATIO_FIELD_NUMBER: _ClassVar[int]
    GUEST_DISPLAY_SIZE_FIELD_NUMBER: _ClassVar[int]
    VM_WINDOW_MODE_FIELD_NUMBER: _ClassVar[int]
    APP_SESSION_ID_FIELD_NUMBER: _ClassVar[int]
    ARCHITECTURE_FIELD_NUMBER: _ClassVar[int]
    WINDOW_ICON_PATH_FIELD_NUMBER: _ClassVar[int]
    GUEST_DISPLAY_ID_FIELD_NUMBER: _ClassVar[int]
    HOST_DISPLAY_ID_FIELD_NUMBER: _ClassVar[int]
    AUDIO_CARD_INDEX_FIELD_NUMBER: _ClassVar[int]
    HMONITOR_FIELD_NUMBER: _ClassVar[int]
    SIDEBAR_STATE_FIELD_NUMBER: _ClassVar[int]
    USER_PROFILE_FIELD_NUMBER: _ClassVar[int]
    VERSION_NAME_FIELD_NUMBER: _ClassVar[int]
    VERSION_CODE_FIELD_NUMBER: _ClassVar[int]
    package_name: str
    app_title: str
    display_ratio: KiwiVmState.DisplayRatio
    guest_display_size: DisplaySize
    vm_window_mode: WindowState.Mode
    app_session_id: str
    architecture: int
    window_icon_path: str
    guest_display_id: int
    host_display_id: int
    audio_card_index: int
    hmonitor: int
    sidebar_state: SidebarState
    user_profile: _shared_pb2.UserProfile
    version_name: str
    version_code: int
    def __init__(self, package_name: _Optional[str] = ..., app_title: _Optional[str] = ..., display_ratio: _Optional[_Union[KiwiVmState.DisplayRatio, str]] = ..., guest_display_size: _Optional[_Union[DisplaySize, _Mapping]] = ..., vm_window_mode: _Optional[_Union[WindowState.Mode, str]] = ..., app_session_id: _Optional[str] = ..., architecture: _Optional[int] = ..., window_icon_path: _Optional[str] = ..., guest_display_id: _Optional[int] = ..., host_display_id: _Optional[int] = ..., audio_card_index: _Optional[int] = ..., hmonitor: _Optional[int] = ..., sidebar_state: _Optional[_Union[SidebarState, _Mapping]] = ..., user_profile: _Optional[_Union[_shared_pb2.UserProfile, _Mapping]] = ..., version_name: _Optional[str] = ..., version_code: _Optional[int] = ...) -> None: ...

class SetWindowThemeRequest(_message.Message):
    __slots__ = ("theme",)
    THEME_FIELD_NUMBER: _ClassVar[int]
    theme: _shared_pb2.SystemTheme
    def __init__(self, theme: _Optional[_Union[_shared_pb2.SystemTheme, str]] = ...) -> None: ...

class SetWindowModeRequest(_message.Message):
    __slots__ = ("window_mode", "user_id", "guest_display_id")
    WINDOW_MODE_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    GUEST_DISPLAY_ID_FIELD_NUMBER: _ClassVar[int]
    window_mode: WindowState.Mode
    user_id: _shared_pb2.AndroidUserId
    guest_display_id: int
    def __init__(self, window_mode: _Optional[_Union[WindowState.Mode, str]] = ..., user_id: _Optional[_Union[_shared_pb2.AndroidUserId, _Mapping]] = ..., guest_display_id: _Optional[int] = ...) -> None: ...

class AddGuestDisplayRequest(_message.Message):
    __slots__ = ("display_settings", "monitor_handle", "enable_dxgi_flip_model")
    DISPLAY_SETTINGS_FIELD_NUMBER: _ClassVar[int]
    MONITOR_HANDLE_FIELD_NUMBER: _ClassVar[int]
    ENABLE_DXGI_FLIP_MODEL_FIELD_NUMBER: _ClassVar[int]
    display_settings: AndroidDisplaySettings
    monitor_handle: int
    enable_dxgi_flip_model: bool
    def __init__(self, display_settings: _Optional[_Union[AndroidDisplaySettings, _Mapping]] = ..., monitor_handle: _Optional[int] = ..., enable_dxgi_flip_model: _Optional[bool] = ...) -> None: ...

class AddGuestDisplayResponse(_message.Message):
    __slots__ = ("success", "hwnd", "host_display_id", "display_density")
    SUCCESS_FIELD_NUMBER: _ClassVar[int]
    HWND_FIELD_NUMBER: _ClassVar[int]
    HOST_DISPLAY_ID_FIELD_NUMBER: _ClassVar[int]
    DISPLAY_DENSITY_FIELD_NUMBER: _ClassVar[int]
    success: bool
    hwnd: int
    host_display_id: int
    display_density: int
    def __init__(self, success: _Optional[bool] = ..., hwnd: _Optional[int] = ..., host_display_id: _Optional[int] = ..., display_density: _Optional[int] = ...) -> None: ...

class RemoveGuestDisplayRequest(_message.Message):
    __slots__ = ("guest_display_id", "host_display_id")
    GUEST_DISPLAY_ID_FIELD_NUMBER: _ClassVar[int]
    HOST_DISPLAY_ID_FIELD_NUMBER: _ClassVar[int]
    guest_display_id: int
    host_display_id: int
    def __init__(self, guest_display_id: _Optional[int] = ..., host_display_id: _Optional[int] = ...) -> None: ...

class RemoveGuestDisplayResponse(_message.Message):
    __slots__ = ("success",)
    SUCCESS_FIELD_NUMBER: _ClassVar[int]
    success: bool
    def __init__(self, success: _Optional[bool] = ...) -> None: ...

class MapHwndToDisplayIdRequest(_message.Message):
    __slots__ = ("hwnd", "guest_display_id")
    HWND_FIELD_NUMBER: _ClassVar[int]
    GUEST_DISPLAY_ID_FIELD_NUMBER: _ClassVar[int]
    hwnd: int
    guest_display_id: int
    def __init__(self, hwnd: _Optional[int] = ..., guest_display_id: _Optional[int] = ...) -> None: ...

class MapHwndToDisplayIdResponse(_message.Message):
    __slots__ = ("success",)
    SUCCESS_FIELD_NUMBER: _ClassVar[int]
    success: bool
    def __init__(self, success: _Optional[bool] = ...) -> None: ...

class HideWindowRequest(_message.Message):
    __slots__ = ("guest_display_id", "host_display_id", "title", "audio_card_index")
    GUEST_DISPLAY_ID_FIELD_NUMBER: _ClassVar[int]
    HOST_DISPLAY_ID_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    AUDIO_CARD_INDEX_FIELD_NUMBER: _ClassVar[int]
    guest_display_id: int
    host_display_id: int
    title: str
    audio_card_index: int
    def __init__(self, guest_display_id: _Optional[int] = ..., host_display_id: _Optional[int] = ..., title: _Optional[str] = ..., audio_card_index: _Optional[int] = ...) -> None: ...

class SetVmMemorySizeRequest(_message.Message):
    __slots__ = ("vm_memory_size_mb",)
    VM_MEMORY_SIZE_MB_FIELD_NUMBER: _ClassVar[int]
    vm_memory_size_mb: int
    def __init__(self, vm_memory_size_mb: _Optional[int] = ...) -> None: ...

class LaunchFeedbackRequest(_message.Message):
    __slots__ = ("post_game_survey_session_id", "post_game_survey_package_name", "last_launched_dev_package", "feedback_entry_point")
    POST_GAME_SURVEY_SESSION_ID_FIELD_NUMBER: _ClassVar[int]
    POST_GAME_SURVEY_PACKAGE_NAME_FIELD_NUMBER: _ClassVar[int]
    LAST_LAUNCHED_DEV_PACKAGE_FIELD_NUMBER: _ClassVar[int]
    FEEDBACK_ENTRY_POINT_FIELD_NUMBER: _ClassVar[int]
    post_game_survey_session_id: str
    post_game_survey_package_name: str
    last_launched_dev_package: str
    feedback_entry_point: _shared_pb2.FeedbackEntryPoint
    def __init__(self, post_game_survey_session_id: _Optional[str] = ..., post_game_survey_package_name: _Optional[str] = ..., last_launched_dev_package: _Optional[str] = ..., feedback_entry_point: _Optional[_Union[_shared_pb2.FeedbackEntryPoint, str]] = ...) -> None: ...

class SecurityTrigger(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class WindowState(_message.Message):
    __slots__ = ("hwnd", "visibility", "mode", "window_handle")
    class Visibility(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        UNKNOWN_VISIBILITY: _ClassVar[WindowState.Visibility]
        HIDDEN: _ClassVar[WindowState.Visibility]
        MINIMIZED: _ClassVar[WindowState.Visibility]
        NORMAL: _ClassVar[WindowState.Visibility]
    UNKNOWN_VISIBILITY: WindowState.Visibility
    HIDDEN: WindowState.Visibility
    MINIMIZED: WindowState.Visibility
    NORMAL: WindowState.Visibility
    class Mode(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        UNKNOWN_MODE: _ClassVar[WindowState.Mode]
        FULLSCREEN: _ClassVar[WindowState.Mode]
        WINDOWED: _ClassVar[WindowState.Mode]
    UNKNOWN_MODE: WindowState.Mode
    FULLSCREEN: WindowState.Mode
    WINDOWED: WindowState.Mode
    HWND_FIELD_NUMBER: _ClassVar[int]
    VISIBILITY_FIELD_NUMBER: _ClassVar[int]
    MODE_FIELD_NUMBER: _ClassVar[int]
    WINDOW_HANDLE_FIELD_NUMBER: _ClassVar[int]
    hwnd: int
    visibility: WindowState.Visibility
    mode: WindowState.Mode
    window_handle: int
    def __init__(self, hwnd: _Optional[int] = ..., visibility: _Optional[_Union[WindowState.Visibility, str]] = ..., mode: _Optional[_Union[WindowState.Mode, str]] = ..., window_handle: _Optional[int] = ...) -> None: ...

class DesktopClientState(_message.Message):
    __slots__ = ("last_user_activity_timestamp_ms", "window")
    LAST_USER_ACTIVITY_TIMESTAMP_MS_FIELD_NUMBER: _ClassVar[int]
    WINDOW_FIELD_NUMBER: _ClassVar[int]
    last_user_activity_timestamp_ms: int
    window: WindowState
    def __init__(self, last_user_activity_timestamp_ms: _Optional[int] = ..., window: _Optional[_Union[WindowState, _Mapping]] = ...) -> None: ...

class SetGuestModeRequest(_message.Message):
    __slots__ = ("mode",)
    MODE_FIELD_NUMBER: _ClassVar[int]
    mode: GuestMode
    def __init__(self, mode: _Optional[_Union[GuestMode, str]] = ...) -> None: ...

class PcsSystemHealthRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class PcsSystemHealthReport(_message.Message):
    __slots__ = ("report_timestamp_ms", "connectivity", "connectivity_timestamp_ms", "connectivity_report_info")
    class Connectivity(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        UNKNOWN: _ClassVar[PcsSystemHealthReport.Connectivity]
        NONE: _ClassVar[PcsSystemHealthReport.Connectivity]
        IPV4: _ClassVar[PcsSystemHealthReport.Connectivity]
        IPV6: _ClassVar[PcsSystemHealthReport.Connectivity]
        DUEL_STACKED: _ClassVar[PcsSystemHealthReport.Connectivity]
    UNKNOWN: PcsSystemHealthReport.Connectivity
    NONE: PcsSystemHealthReport.Connectivity
    IPV4: PcsSystemHealthReport.Connectivity
    IPV6: PcsSystemHealthReport.Connectivity
    DUEL_STACKED: PcsSystemHealthReport.Connectivity
    REPORT_TIMESTAMP_MS_FIELD_NUMBER: _ClassVar[int]
    CONNECTIVITY_FIELD_NUMBER: _ClassVar[int]
    CONNECTIVITY_TIMESTAMP_MS_FIELD_NUMBER: _ClassVar[int]
    CONNECTIVITY_REPORT_INFO_FIELD_NUMBER: _ClassVar[int]
    report_timestamp_ms: int
    connectivity: PcsSystemHealthReport.Connectivity
    connectivity_timestamp_ms: int
    connectivity_report_info: ConnectivityReportInfo
    def __init__(self, report_timestamp_ms: _Optional[int] = ..., connectivity: _Optional[_Union[PcsSystemHealthReport.Connectivity, str]] = ..., connectivity_timestamp_ms: _Optional[int] = ..., connectivity_report_info: _Optional[_Union[ConnectivityReportInfo, _Mapping]] = ...) -> None: ...

class PlayProtectScanRequest(_message.Message):
    __slots__ = ("user_id",)
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    user_id: _shared_pb2.AndroidUserId
    def __init__(self, user_id: _Optional[_Union[_shared_pb2.AndroidUserId, _Mapping]] = ...) -> None: ...

class PlayProtectUnsafeAppVerdict(_message.Message):
    __slots__ = ("installed", "enabled", "system", "threat_classification", "localized_threat_description", "threat_type", "should_hide_warning", "package_name", "localized_app_name", "auto_disabled", "play_update_available")
    INSTALLED_FIELD_NUMBER: _ClassVar[int]
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    SYSTEM_FIELD_NUMBER: _ClassVar[int]
    THREAT_CLASSIFICATION_FIELD_NUMBER: _ClassVar[int]
    LOCALIZED_THREAT_DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    THREAT_TYPE_FIELD_NUMBER: _ClassVar[int]
    SHOULD_HIDE_WARNING_FIELD_NUMBER: _ClassVar[int]
    PACKAGE_NAME_FIELD_NUMBER: _ClassVar[int]
    LOCALIZED_APP_NAME_FIELD_NUMBER: _ClassVar[int]
    AUTO_DISABLED_FIELD_NUMBER: _ClassVar[int]
    PLAY_UPDATE_AVAILABLE_FIELD_NUMBER: _ClassVar[int]
    installed: bool
    enabled: bool
    system: bool
    threat_classification: int
    localized_threat_description: str
    threat_type: str
    should_hide_warning: bool
    package_name: str
    localized_app_name: str
    auto_disabled: bool
    play_update_available: bool
    def __init__(self, installed: _Optional[bool] = ..., enabled: _Optional[bool] = ..., system: _Optional[bool] = ..., threat_classification: _Optional[int] = ..., localized_threat_description: _Optional[str] = ..., threat_type: _Optional[str] = ..., should_hide_warning: _Optional[bool] = ..., package_name: _Optional[str] = ..., localized_app_name: _Optional[str] = ..., auto_disabled: _Optional[bool] = ..., play_update_available: _Optional[bool] = ...) -> None: ...

class PlayProtectScanResult(_message.Message):
    __slots__ = ("verdicts", "user_id")
    VERDICTS_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    verdicts: _containers.RepeatedCompositeFieldContainer[PlayProtectUnsafeAppVerdict]
    user_id: _shared_pb2.AndroidUserId
    def __init__(self, verdicts: _Optional[_Iterable[_Union[PlayProtectUnsafeAppVerdict, _Mapping]]] = ..., user_id: _Optional[_Union[_shared_pb2.AndroidUserId, _Mapping]] = ...) -> None: ...

class AndroidNetworkInfo(_message.Message):
    __slots__ = ("detailed_state",)
    class DetailedState(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        UNKNOWN: _ClassVar[AndroidNetworkInfo.DetailedState]
        IDLE: _ClassVar[AndroidNetworkInfo.DetailedState]
        SCANNING: _ClassVar[AndroidNetworkInfo.DetailedState]
        CONNECTING: _ClassVar[AndroidNetworkInfo.DetailedState]
        AUTHENTICATING: _ClassVar[AndroidNetworkInfo.DetailedState]
        OBTAINING_IPADDR: _ClassVar[AndroidNetworkInfo.DetailedState]
        CONNECTED: _ClassVar[AndroidNetworkInfo.DetailedState]
        SUSPENDED: _ClassVar[AndroidNetworkInfo.DetailedState]
        DISCONNECTING: _ClassVar[AndroidNetworkInfo.DetailedState]
        DISCONNECTED: _ClassVar[AndroidNetworkInfo.DetailedState]
        FAILED: _ClassVar[AndroidNetworkInfo.DetailedState]
        BLOCKED: _ClassVar[AndroidNetworkInfo.DetailedState]
        VERIFYING_POOR_LINK: _ClassVar[AndroidNetworkInfo.DetailedState]
        CAPTIVE_PORTAL_CHECK: _ClassVar[AndroidNetworkInfo.DetailedState]
    UNKNOWN: AndroidNetworkInfo.DetailedState
    IDLE: AndroidNetworkInfo.DetailedState
    SCANNING: AndroidNetworkInfo.DetailedState
    CONNECTING: AndroidNetworkInfo.DetailedState
    AUTHENTICATING: AndroidNetworkInfo.DetailedState
    OBTAINING_IPADDR: AndroidNetworkInfo.DetailedState
    CONNECTED: AndroidNetworkInfo.DetailedState
    SUSPENDED: AndroidNetworkInfo.DetailedState
    DISCONNECTING: AndroidNetworkInfo.DetailedState
    DISCONNECTED: AndroidNetworkInfo.DetailedState
    FAILED: AndroidNetworkInfo.DetailedState
    BLOCKED: AndroidNetworkInfo.DetailedState
    VERIFYING_POOR_LINK: AndroidNetworkInfo.DetailedState
    CAPTIVE_PORTAL_CHECK: AndroidNetworkInfo.DetailedState
    DETAILED_STATE_FIELD_NUMBER: _ClassVar[int]
    detailed_state: AndroidNetworkInfo.DetailedState
    def __init__(self, detailed_state: _Optional[_Union[AndroidNetworkInfo.DetailedState, str]] = ...) -> None: ...

class NetworkLinkInfo(_message.Message):
    __slots__ = ("type",)
    class Type(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        UNKNOWN: _ClassVar[NetworkLinkInfo.Type]
        NONE: _ClassVar[NetworkLinkInfo.Type]
        IPV4: _ClassVar[NetworkLinkInfo.Type]
        IPV6: _ClassVar[NetworkLinkInfo.Type]
        DUAL_STACKED: _ClassVar[NetworkLinkInfo.Type]
    UNKNOWN: NetworkLinkInfo.Type
    NONE: NetworkLinkInfo.Type
    IPV4: NetworkLinkInfo.Type
    IPV6: NetworkLinkInfo.Type
    DUAL_STACKED: NetworkLinkInfo.Type
    TYPE_FIELD_NUMBER: _ClassVar[int]
    type: NetworkLinkInfo.Type
    def __init__(self, type: _Optional[_Union[NetworkLinkInfo.Type, str]] = ...) -> None: ...

class NetworkTransportInfo(_message.Message):
    __slots__ = ("type",)
    class Type(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        UNKNOWN: _ClassVar[NetworkTransportInfo.Type]
        ETHERNET: _ClassVar[NetworkTransportInfo.Type]
        WIFI: _ClassVar[NetworkTransportInfo.Type]
    UNKNOWN: NetworkTransportInfo.Type
    ETHERNET: NetworkTransportInfo.Type
    WIFI: NetworkTransportInfo.Type
    TYPE_FIELD_NUMBER: _ClassVar[int]
    type: NetworkTransportInfo.Type
    def __init__(self, type: _Optional[_Union[NetworkTransportInfo.Type, str]] = ...) -> None: ...

class NetworkInfo(_message.Message):
    __slots__ = ("network_link_info", "network_transport_info", "android_network_info")
    NETWORK_LINK_INFO_FIELD_NUMBER: _ClassVar[int]
    NETWORK_TRANSPORT_INFO_FIELD_NUMBER: _ClassVar[int]
    ANDROID_NETWORK_INFO_FIELD_NUMBER: _ClassVar[int]
    network_link_info: NetworkLinkInfo
    network_transport_info: NetworkTransportInfo
    android_network_info: AndroidNetworkInfo
    def __init__(self, network_link_info: _Optional[_Union[NetworkLinkInfo, _Mapping]] = ..., network_transport_info: _Optional[_Union[NetworkTransportInfo, _Mapping]] = ..., android_network_info: _Optional[_Union[AndroidNetworkInfo, _Mapping]] = ...) -> None: ...

class ConnectivityCheck(_message.Message):
    __slots__ = ("type", "result", "completion_timestamp_ms", "elapsed_time_ms")
    class Type(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        NONE: _ClassVar[ConnectivityCheck.Type]
        DNS_RESOLUTION: _ClassVar[ConnectivityCheck.Type]
        HTTP_CONNECTION: _ClassVar[ConnectivityCheck.Type]
        HTTPS_CONNECTION: _ClassVar[ConnectivityCheck.Type]
    NONE: ConnectivityCheck.Type
    DNS_RESOLUTION: ConnectivityCheck.Type
    HTTP_CONNECTION: ConnectivityCheck.Type
    HTTPS_CONNECTION: ConnectivityCheck.Type
    class Result(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        UNKNOWN: _ClassVar[ConnectivityCheck.Result]
        PASSED: _ClassVar[ConnectivityCheck.Result]
        FAILED: _ClassVar[ConnectivityCheck.Result]
        FAILED_TIMEOUT: _ClassVar[ConnectivityCheck.Result]
    UNKNOWN: ConnectivityCheck.Result
    PASSED: ConnectivityCheck.Result
    FAILED: ConnectivityCheck.Result
    FAILED_TIMEOUT: ConnectivityCheck.Result
    TYPE_FIELD_NUMBER: _ClassVar[int]
    RESULT_FIELD_NUMBER: _ClassVar[int]
    COMPLETION_TIMESTAMP_MS_FIELD_NUMBER: _ClassVar[int]
    ELAPSED_TIME_MS_FIELD_NUMBER: _ClassVar[int]
    type: ConnectivityCheck.Type
    result: ConnectivityCheck.Result
    completion_timestamp_ms: int
    elapsed_time_ms: int
    def __init__(self, type: _Optional[_Union[ConnectivityCheck.Type, str]] = ..., result: _Optional[_Union[ConnectivityCheck.Result, str]] = ..., completion_timestamp_ms: _Optional[int] = ..., elapsed_time_ms: _Optional[int] = ...) -> None: ...

class ConnectivityReport(_message.Message):
    __slots__ = ("network_info", "connectivity_check")
    NETWORK_INFO_FIELD_NUMBER: _ClassVar[int]
    CONNECTIVITY_CHECK_FIELD_NUMBER: _ClassVar[int]
    network_info: NetworkInfo
    connectivity_check: _containers.RepeatedCompositeFieldContainer[ConnectivityCheck]
    def __init__(self, network_info: _Optional[_Union[NetworkInfo, _Mapping]] = ..., connectivity_check: _Optional[_Iterable[_Union[ConnectivityCheck, _Mapping]]] = ...) -> None: ...

class ConnectivityReportInfo(_message.Message):
    __slots__ = ("connectivity_report", "completion_timestamp_ms")
    CONNECTIVITY_REPORT_FIELD_NUMBER: _ClassVar[int]
    COMPLETION_TIMESTAMP_MS_FIELD_NUMBER: _ClassVar[int]
    connectivity_report: _containers.RepeatedCompositeFieldContainer[ConnectivityReport]
    completion_timestamp_ms: int
    def __init__(self, connectivity_report: _Optional[_Iterable[_Union[ConnectivityReport, _Mapping]]] = ..., completion_timestamp_ms: _Optional[int] = ...) -> None: ...

class GpuPerformanceMetricsRequest(_message.Message):
    __slots__ = ("host_display_id", "durations_sec")
    HOST_DISPLAY_ID_FIELD_NUMBER: _ClassVar[int]
    DURATIONS_SEC_FIELD_NUMBER: _ClassVar[int]
    host_display_id: int
    durations_sec: _containers.RepeatedScalarFieldContainer[int]
    def __init__(self, host_display_id: _Optional[int] = ..., durations_sec: _Optional[_Iterable[int]] = ...) -> None: ...

class KiwiVmSystemHealthRequest(_message.Message):
    __slots__ = ("gpu_performance_metrics_requests",)
    GPU_PERFORMANCE_METRICS_REQUESTS_FIELD_NUMBER: _ClassVar[int]
    gpu_performance_metrics_requests: _containers.RepeatedCompositeFieldContainer[GpuPerformanceMetricsRequest]
    def __init__(self, gpu_performance_metrics_requests: _Optional[_Iterable[_Union[GpuPerformanceMetricsRequest, _Mapping]]] = ...) -> None: ...

class GpuPerformanceMetrics(_message.Message):
    __slots__ = ("frames_per_second", "weighted_consistency", "p99_frame_delay_ms")
    FRAMES_PER_SECOND_FIELD_NUMBER: _ClassVar[int]
    WEIGHTED_CONSISTENCY_FIELD_NUMBER: _ClassVar[int]
    P99_FRAME_DELAY_MS_FIELD_NUMBER: _ClassVar[int]
    frames_per_second: float
    weighted_consistency: float
    p99_frame_delay_ms: float
    def __init__(self, frames_per_second: _Optional[float] = ..., weighted_consistency: _Optional[float] = ..., p99_frame_delay_ms: _Optional[float] = ...) -> None: ...

class GpuPerformanceMetricsReport(_message.Message):
    __slots__ = ("host_display_id", "metrics")
    class MetricsEntry(_message.Message):
        __slots__ = ("key", "value")
        KEY_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        key: int
        value: GpuPerformanceMetrics
        def __init__(self, key: _Optional[int] = ..., value: _Optional[_Union[GpuPerformanceMetrics, _Mapping]] = ...) -> None: ...
    HOST_DISPLAY_ID_FIELD_NUMBER: _ClassVar[int]
    METRICS_FIELD_NUMBER: _ClassVar[int]
    host_display_id: int
    metrics: _containers.MessageMap[int, GpuPerformanceMetrics]
    def __init__(self, host_display_id: _Optional[int] = ..., metrics: _Optional[_Mapping[int, GpuPerformanceMetrics]] = ...) -> None: ...

class KiwiVmSystemHealthReport(_message.Message):
    __slots__ = ("gpu_performance_metrics_reports",)
    GPU_PERFORMANCE_METRICS_REPORTS_FIELD_NUMBER: _ClassVar[int]
    gpu_performance_metrics_reports: _containers.RepeatedCompositeFieldContainer[GpuPerformanceMetricsReport]
    def __init__(self, gpu_performance_metrics_reports: _Optional[_Iterable[_Union[GpuPerformanceMetricsReport, _Mapping]]] = ...) -> None: ...

class LaunchAdvancedSettingsRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class OpenPostGameSurveyRequest(_message.Message):
    __slots__ = ("package_name", "session_duration_seconds", "package_architecture", "product_metadata")
    class ProductMetadataEntry(_message.Message):
        __slots__ = ("key", "value")
        KEY_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        key: str
        value: str
        def __init__(self, key: _Optional[str] = ..., value: _Optional[str] = ...) -> None: ...
    PACKAGE_NAME_FIELD_NUMBER: _ClassVar[int]
    SESSION_DURATION_SECONDS_FIELD_NUMBER: _ClassVar[int]
    PACKAGE_ARCHITECTURE_FIELD_NUMBER: _ClassVar[int]
    PRODUCT_METADATA_FIELD_NUMBER: _ClassVar[int]
    package_name: str
    session_duration_seconds: int
    package_architecture: int
    product_metadata: _containers.ScalarMap[str, str]
    def __init__(self, package_name: _Optional[str] = ..., session_duration_seconds: _Optional[int] = ..., package_architecture: _Optional[int] = ..., product_metadata: _Optional[_Mapping[str, str]] = ...) -> None: ...

class UpdateGameRequest(_message.Message):
    __slots__ = ("package_name", "android_app_library_id")
    PACKAGE_NAME_FIELD_NUMBER: _ClassVar[int]
    ANDROID_APP_LIBRARY_ID_FIELD_NUMBER: _ClassVar[int]
    package_name: str
    android_app_library_id: str
    def __init__(self, package_name: _Optional[str] = ..., android_app_library_id: _Optional[str] = ...) -> None: ...

class ConfirmAccountSwitchRequest(_message.Message):
    __slots__ = ("confirmed",)
    CONFIRMED_FIELD_NUMBER: _ClassVar[int]
    confirmed: bool
    def __init__(self, confirmed: _Optional[bool] = ...) -> None: ...

class ResetPurchaseAuthSettingsRequest(_message.Message):
    __slots__ = ("request_id", "attempts", "user_id")
    REQUEST_ID_FIELD_NUMBER: _ClassVar[int]
    ATTEMPTS_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    request_id: int
    attempts: int
    user_id: _shared_pb2.AndroidUserId
    def __init__(self, request_id: _Optional[int] = ..., attempts: _Optional[int] = ..., user_id: _Optional[_Union[_shared_pb2.AndroidUserId, _Mapping]] = ...) -> None: ...

class ResetPurchaseAuthSettingsResult(_message.Message):
    __slots__ = ("is_success", "request_id", "user_id")
    IS_SUCCESS_FIELD_NUMBER: _ClassVar[int]
    REQUEST_ID_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    is_success: bool
    request_id: int
    user_id: _shared_pb2.AndroidUserId
    def __init__(self, is_success: _Optional[bool] = ..., request_id: _Optional[int] = ..., user_id: _Optional[_Union[_shared_pb2.AndroidUserId, _Mapping]] = ...) -> None: ...

class ResetAdIdRequest(_message.Message):
    __slots__ = ("request_id", "attempts", "user_id")
    REQUEST_ID_FIELD_NUMBER: _ClassVar[int]
    ATTEMPTS_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    request_id: int
    attempts: int
    user_id: _shared_pb2.AndroidUserId
    def __init__(self, request_id: _Optional[int] = ..., attempts: _Optional[int] = ..., user_id: _Optional[_Union[_shared_pb2.AndroidUserId, _Mapping]] = ...) -> None: ...

class ResetAdIdResult(_message.Message):
    __slots__ = ("is_success", "request_id", "user_id")
    IS_SUCCESS_FIELD_NUMBER: _ClassVar[int]
    REQUEST_ID_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    is_success: bool
    request_id: int
    user_id: _shared_pb2.AndroidUserId
    def __init__(self, is_success: _Optional[bool] = ..., request_id: _Optional[int] = ..., user_id: _Optional[_Union[_shared_pb2.AndroidUserId, _Mapping]] = ...) -> None: ...

class SetAndroidDisplayRequest(_message.Message):
    __slots__ = ("display_settings", "guest_display_id")
    DISPLAY_SETTINGS_FIELD_NUMBER: _ClassVar[int]
    GUEST_DISPLAY_ID_FIELD_NUMBER: _ClassVar[int]
    display_settings: AndroidDisplaySettings
    guest_display_id: int
    def __init__(self, display_settings: _Optional[_Union[AndroidDisplaySettings, _Mapping]] = ..., guest_display_id: _Optional[int] = ...) -> None: ...

class ChangeAndroidResolutionRequest(_message.Message):
    __slots__ = ("package_name", "display_size", "guest_display_id")
    PACKAGE_NAME_FIELD_NUMBER: _ClassVar[int]
    DISPLAY_SIZE_FIELD_NUMBER: _ClassVar[int]
    GUEST_DISPLAY_ID_FIELD_NUMBER: _ClassVar[int]
    package_name: str
    display_size: _shared_pb2.DisplaySize
    guest_display_id: int
    def __init__(self, package_name: _Optional[str] = ..., display_size: _Optional[_Union[_shared_pb2.DisplaySize, _Mapping]] = ..., guest_display_id: _Optional[int] = ...) -> None: ...

class SleepVmRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class SleepVmResponse(_message.Message):
    __slots__ = ("success",)
    SUCCESS_FIELD_NUMBER: _ClassVar[int]
    success: bool
    def __init__(self, success: _Optional[bool] = ...) -> None: ...

class KillVmRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class SnapshotVmRequest(_message.Message):
    __slots__ = ("snapshot_path",)
    SNAPSHOT_PATH_FIELD_NUMBER: _ClassVar[int]
    snapshot_path: str
    def __init__(self, snapshot_path: _Optional[str] = ...) -> None: ...

class SnapshotVmResponse(_message.Message):
    __slots__ = ("success",)
    SUCCESS_FIELD_NUMBER: _ClassVar[int]
    success: bool
    def __init__(self, success: _Optional[bool] = ...) -> None: ...

class SuspendVmRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ResumeVmRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class SetMouseInputModeRequest(_message.Message):
    __slots__ = ("mouse_input_mode", "captured_cursor_acceleration", "guest_display_id", "host_display_id")
    MOUSE_INPUT_MODE_FIELD_NUMBER: _ClassVar[int]
    CAPTURED_CURSOR_ACCELERATION_FIELD_NUMBER: _ClassVar[int]
    GUEST_DISPLAY_ID_FIELD_NUMBER: _ClassVar[int]
    HOST_DISPLAY_ID_FIELD_NUMBER: _ClassVar[int]
    mouse_input_mode: App.MouseInputMode
    captured_cursor_acceleration: bool
    guest_display_id: int
    host_display_id: int
    def __init__(self, mouse_input_mode: _Optional[_Union[App.MouseInputMode, str]] = ..., captured_cursor_acceleration: _Optional[bool] = ..., guest_display_id: _Optional[int] = ..., host_display_id: _Optional[int] = ...) -> None: ...

class LaunchOssLicensePageRequest(_message.Message):
    __slots__ = ("license_page",)
    class LicensePage(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        UNKNOWN: _ClassVar[LaunchOssLicensePageRequest.LicensePage]
        GOOGLE_PLAY_STORE: _ClassVar[LaunchOssLicensePageRequest.LicensePage]
        GOOGLE_PLAY_GAMES: _ClassVar[LaunchOssLicensePageRequest.LicensePage]
        GOOGLE_PLAY_SERVICES: _ClassVar[LaunchOssLicensePageRequest.LicensePage]
    UNKNOWN: LaunchOssLicensePageRequest.LicensePage
    GOOGLE_PLAY_STORE: LaunchOssLicensePageRequest.LicensePage
    GOOGLE_PLAY_GAMES: LaunchOssLicensePageRequest.LicensePage
    GOOGLE_PLAY_SERVICES: LaunchOssLicensePageRequest.LicensePage
    LICENSE_PAGE_FIELD_NUMBER: _ClassVar[int]
    license_page: LaunchOssLicensePageRequest.LicensePage
    def __init__(self, license_page: _Optional[_Union[LaunchOssLicensePageRequest.LicensePage, str]] = ...) -> None: ...

class WindowSettingsState(_message.Message):
    __slots__ = ("window_mode", "guest_display_id")
    WINDOW_MODE_FIELD_NUMBER: _ClassVar[int]
    GUEST_DISPLAY_ID_FIELD_NUMBER: _ClassVar[int]
    window_mode: WindowState.Mode
    guest_display_id: int
    def __init__(self, window_mode: _Optional[_Union[WindowState.Mode, str]] = ..., guest_display_id: _Optional[int] = ...) -> None: ...

class SetAudioStateRequest(_message.Message):
    __slots__ = ("is_mute", "pcm_card_index", "is_stopping")
    IS_MUTE_FIELD_NUMBER: _ClassVar[int]
    PCM_CARD_INDEX_FIELD_NUMBER: _ClassVar[int]
    IS_STOPPING_FIELD_NUMBER: _ClassVar[int]
    is_mute: bool
    pcm_card_index: int
    is_stopping: bool
    def __init__(self, is_mute: _Optional[bool] = ..., pcm_card_index: _Optional[int] = ..., is_stopping: _Optional[bool] = ...) -> None: ...

class SetOverlayStateRequest(_message.Message):
    __slots__ = ("is_visible", "guest_display_id", "is_fps_setting_enabled", "game_control_hints_enabled", "sidebar_visibility")
    IS_VISIBLE_FIELD_NUMBER: _ClassVar[int]
    GUEST_DISPLAY_ID_FIELD_NUMBER: _ClassVar[int]
    IS_FPS_SETTING_ENABLED_FIELD_NUMBER: _ClassVar[int]
    GAME_CONTROL_HINTS_ENABLED_FIELD_NUMBER: _ClassVar[int]
    SIDEBAR_VISIBILITY_FIELD_NUMBER: _ClassVar[int]
    is_visible: bool
    guest_display_id: int
    is_fps_setting_enabled: bool
    game_control_hints_enabled: bool
    sidebar_visibility: SidebarState.SidebarVisibility
    def __init__(self, is_visible: _Optional[bool] = ..., guest_display_id: _Optional[int] = ..., is_fps_setting_enabled: _Optional[bool] = ..., game_control_hints_enabled: _Optional[bool] = ..., sidebar_visibility: _Optional[_Union[SidebarState.SidebarVisibility, str]] = ...) -> None: ...

class SessionInvariantsRequest(_message.Message):
    __slots__ = ("serialized_session_invariants",)
    SERIALIZED_SESSION_INVARIANTS_FIELD_NUMBER: _ClassVar[int]
    serialized_session_invariants: bytes
    def __init__(self, serialized_session_invariants: _Optional[bytes] = ...) -> None: ...

class GlobalStateRequest(_message.Message):
    __slots__ = ("serialized_global_state",)
    SERIALIZED_GLOBAL_STATE_FIELD_NUMBER: _ClassVar[int]
    serialized_global_state: bytes
    def __init__(self, serialized_global_state: _Optional[bytes] = ...) -> None: ...

class ForegroundingPermissionRequest(_message.Message):
    __slots__ = ("process_id",)
    PROCESS_ID_FIELD_NUMBER: _ClassVar[int]
    process_id: int
    def __init__(self, process_id: _Optional[int] = ...) -> None: ...

class ForegroundingPermissionResult(_message.Message):
    __slots__ = ("succeeded",)
    SUCCEEDED_FIELD_NUMBER: _ClassVar[int]
    succeeded: bool
    def __init__(self, succeeded: _Optional[bool] = ...) -> None: ...

class SetAuthTokenRequest(_message.Message):
    __slots__ = ("auth_token",)
    AUTH_TOKEN_FIELD_NUMBER: _ClassVar[int]
    auth_token: str
    def __init__(self, auth_token: _Optional[str] = ...) -> None: ...

class CrashReportRequest(_message.Message):
    __slots__ = ("reason",)
    class CrashReportReason(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        UNKNOWN: _ClassVar[CrashReportRequest.CrashReportReason]
        ANR: _ClassVar[CrashReportRequest.CrashReportReason]
        PCS_CONNECTION_FAILED: _ClassVar[CrashReportRequest.CrashReportReason]
        GFXSTREAM_RENDER_THREAD_HANG: _ClassVar[CrashReportRequest.CrashReportReason]
        GFXSTREAM_SYNC_THREAD_HANG: _ClassVar[CrashReportRequest.CrashReportReason]
        GUEST_INTERNET_LOST_BUT_HOST_CONNECTED: _ClassVar[CrashReportRequest.CrashReportReason]
        GFXSTREAM_OTHER_HANG: _ClassVar[CrashReportRequest.CrashReportReason]
    UNKNOWN: CrashReportRequest.CrashReportReason
    ANR: CrashReportRequest.CrashReportReason
    PCS_CONNECTION_FAILED: CrashReportRequest.CrashReportReason
    GFXSTREAM_RENDER_THREAD_HANG: CrashReportRequest.CrashReportReason
    GFXSTREAM_SYNC_THREAD_HANG: CrashReportRequest.CrashReportReason
    GUEST_INTERNET_LOST_BUT_HOST_CONNECTED: CrashReportRequest.CrashReportReason
    GFXSTREAM_OTHER_HANG: CrashReportRequest.CrashReportReason
    REASON_FIELD_NUMBER: _ClassVar[int]
    reason: CrashReportRequest.CrashReportReason
    def __init__(self, reason: _Optional[_Union[CrashReportRequest.CrashReportReason, str]] = ...) -> None: ...

class ConfigureHypervisorRequest(_message.Message):
    __slots__ = ("details_page_package_name",)
    DETAILS_PAGE_PACKAGE_NAME_FIELD_NUMBER: _ClassVar[int]
    details_page_package_name: str
    def __init__(self, details_page_package_name: _Optional[str] = ...) -> None: ...

class GpuMemoryCheckResult(_message.Message):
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
        type_results: _containers.RepeatedCompositeFieldContainer[GpuMemoryCheckResult.TypeResult]
        def __init__(self, vk_gpu_name: _Optional[str] = ..., vk_api_version: _Optional[int] = ..., vk_driver_version: _Optional[int] = ..., vk_device_type: _Optional[int] = ..., num_types: _Optional[int] = ..., type_results: _Optional[_Iterable[_Union[GpuMemoryCheckResult.TypeResult, _Mapping]]] = ...) -> None: ...
    DEVICE_RESULTS_FIELD_NUMBER: _ClassVar[int]
    device_results: _containers.RepeatedCompositeFieldContainer[GpuMemoryCheckResult.DeviceResult]
    def __init__(self, device_results: _Optional[_Iterable[_Union[GpuMemoryCheckResult.DeviceResult, _Mapping]]] = ...) -> None: ...

class CollectMiniBugReportRequest(_message.Message):
    __slots__ = ("id", "sources")
    ID_FIELD_NUMBER: _ClassVar[int]
    SOURCES_FIELD_NUMBER: _ClassVar[int]
    id: str
    sources: _containers.RepeatedCompositeFieldContainer[MiniBugReportSource]
    def __init__(self, id: _Optional[str] = ..., sources: _Optional[_Iterable[_Union[MiniBugReportSource, _Mapping]]] = ...) -> None: ...

class MiniBugReportSource(_message.Message):
    __slots__ = ("source_to_dump",)
    class SourceToDump(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        UNKNOWN: _ClassVar[MiniBugReportSource.SourceToDump]
        DUMP_SERVICE_SURFACE_FLINGER: _ClassVar[MiniBugReportSource.SourceToDump]
        DUMP_SERVICE_ACTIVITY: _ClassVar[MiniBugReportSource.SourceToDump]
        DUMP_SERVICE_CPU_INFO: _ClassVar[MiniBugReportSource.SourceToDump]
        DUMP_SERVICE_INPUT: _ClassVar[MiniBugReportSource.SourceToDump]
        DUMP_SERVICE_INPUT_METHOD: _ClassVar[MiniBugReportSource.SourceToDump]
        DUMP_SERVICE_NOTIFICATION: _ClassVar[MiniBugReportSource.SourceToDump]
        DUMP_SERVICE_WINDOW: _ClassVar[MiniBugReportSource.SourceToDump]
        DUMP_SERVICE_MEM_INFO: _ClassVar[MiniBugReportSource.SourceToDump]
        DUMP_SERVICE_ALARM: _ClassVar[MiniBugReportSource.SourceToDump]
        DUMP_SERVICE_CACHE_INFO: _ClassVar[MiniBugReportSource.SourceToDump]
        DUMP_SERVICE_CONNECTIVITY: _ClassVar[MiniBugReportSource.SourceToDump]
        DUMP_SERVICE_CONN_METRICS: _ClassVar[MiniBugReportSource.SourceToDump]
        DUMP_SERVICE_DISK_STATS: _ClassVar[MiniBugReportSource.SourceToDump]
        DUMP_SERVICE_DROPBOX: _ClassVar[MiniBugReportSource.SourceToDump]
        DUMP_SERVICE_ETHERNET: _ClassVar[MiniBugReportSource.SourceToDump]
        DUMP_SERVICE_GFX_INFO: _ClassVar[MiniBugReportSource.SourceToDump]
        DUMP_SERVICE_GRAPHICS_STATS: _ClassVar[MiniBugReportSource.SourceToDump]
        DUMP_SERVICE_PROC_STATS: _ClassVar[MiniBugReportSource.SourceToDump]
        DUMP_SERVICE_SETTINGS: _ClassVar[MiniBugReportSource.SourceToDump]
    UNKNOWN: MiniBugReportSource.SourceToDump
    DUMP_SERVICE_SURFACE_FLINGER: MiniBugReportSource.SourceToDump
    DUMP_SERVICE_ACTIVITY: MiniBugReportSource.SourceToDump
    DUMP_SERVICE_CPU_INFO: MiniBugReportSource.SourceToDump
    DUMP_SERVICE_INPUT: MiniBugReportSource.SourceToDump
    DUMP_SERVICE_INPUT_METHOD: MiniBugReportSource.SourceToDump
    DUMP_SERVICE_NOTIFICATION: MiniBugReportSource.SourceToDump
    DUMP_SERVICE_WINDOW: MiniBugReportSource.SourceToDump
    DUMP_SERVICE_MEM_INFO: MiniBugReportSource.SourceToDump
    DUMP_SERVICE_ALARM: MiniBugReportSource.SourceToDump
    DUMP_SERVICE_CACHE_INFO: MiniBugReportSource.SourceToDump
    DUMP_SERVICE_CONNECTIVITY: MiniBugReportSource.SourceToDump
    DUMP_SERVICE_CONN_METRICS: MiniBugReportSource.SourceToDump
    DUMP_SERVICE_DISK_STATS: MiniBugReportSource.SourceToDump
    DUMP_SERVICE_DROPBOX: MiniBugReportSource.SourceToDump
    DUMP_SERVICE_ETHERNET: MiniBugReportSource.SourceToDump
    DUMP_SERVICE_GFX_INFO: MiniBugReportSource.SourceToDump
    DUMP_SERVICE_GRAPHICS_STATS: MiniBugReportSource.SourceToDump
    DUMP_SERVICE_PROC_STATS: MiniBugReportSource.SourceToDump
    DUMP_SERVICE_SETTINGS: MiniBugReportSource.SourceToDump
    SOURCE_TO_DUMP_FIELD_NUMBER: _ClassVar[int]
    source_to_dump: MiniBugReportSource.SourceToDump
    def __init__(self, source_to_dump: _Optional[_Union[MiniBugReportSource.SourceToDump, str]] = ...) -> None: ...

class CancelMiniBugReportCollectionRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class MiniBugReportResult(_message.Message):
    __slots__ = ("id", "source", "completed", "failure")
    class Completed(_message.Message):
        __slots__ = ("collected_source_dump",)
        COLLECTED_SOURCE_DUMP_FIELD_NUMBER: _ClassVar[int]
        collected_source_dump: str
        def __init__(self, collected_source_dump: _Optional[str] = ...) -> None: ...
    class Failure(_message.Message):
        __slots__ = ("error_message",)
        ERROR_MESSAGE_FIELD_NUMBER: _ClassVar[int]
        error_message: str
        def __init__(self, error_message: _Optional[str] = ...) -> None: ...
    ID_FIELD_NUMBER: _ClassVar[int]
    SOURCE_FIELD_NUMBER: _ClassVar[int]
    COMPLETED_FIELD_NUMBER: _ClassVar[int]
    FAILURE_FIELD_NUMBER: _ClassVar[int]
    id: str
    source: MiniBugReportSource
    completed: MiniBugReportResult.Completed
    failure: MiniBugReportResult.Failure
    def __init__(self, id: _Optional[str] = ..., source: _Optional[_Union[MiniBugReportSource, _Mapping]] = ..., completed: _Optional[_Union[MiniBugReportResult.Completed, _Mapping]] = ..., failure: _Optional[_Union[MiniBugReportResult.Failure, _Mapping]] = ...) -> None: ...

class LaunchSettingsRequest(_message.Message):
    __slots__ = ("setting",)
    class Setting(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        UNSPECIFIED_SETTING: _ClassVar[LaunchSettingsRequest.Setting]
        AD_SETTING: _ClassVar[LaunchSettingsRequest.Setting]
        PERMISSIONS_SETTING: _ClassVar[LaunchSettingsRequest.Setting]
        PERMISSIONS_SETTING_MICROPHONE: _ClassVar[LaunchSettingsRequest.Setting]
        GAME_NOTIFICATIONS_SETTING: _ClassVar[LaunchSettingsRequest.Setting]
    UNSPECIFIED_SETTING: LaunchSettingsRequest.Setting
    AD_SETTING: LaunchSettingsRequest.Setting
    PERMISSIONS_SETTING: LaunchSettingsRequest.Setting
    PERMISSIONS_SETTING_MICROPHONE: LaunchSettingsRequest.Setting
    GAME_NOTIFICATIONS_SETTING: LaunchSettingsRequest.Setting
    SETTING_FIELD_NUMBER: _ClassVar[int]
    setting: LaunchSettingsRequest.Setting
    def __init__(self, setting: _Optional[_Union[LaunchSettingsRequest.Setting, str]] = ...) -> None: ...

class ShowAboutBoxRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class InAppPurchaseHintRequest(_message.Message):
    __slots__ = ("user_id",)
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    user_id: _shared_pb2.AndroidUserId
    def __init__(self, user_id: _Optional[_Union[_shared_pb2.AndroidUserId, _Mapping]] = ...) -> None: ...

class StartTraceRequest(_message.Message):
    __slots__ = ("trace_config",)
    TRACE_CONFIG_FIELD_NUMBER: _ClassVar[int]
    trace_config: str
    def __init__(self, trace_config: _Optional[str] = ...) -> None: ...

class StopTraceRequest(_message.Message):
    __slots__ = ("guest_trace_data",)
    GUEST_TRACE_DATA_FIELD_NUMBER: _ClassVar[int]
    guest_trace_data: bytes
    def __init__(self, guest_trace_data: _Optional[bytes] = ...) -> None: ...

class StopTraceResponse(_message.Message):
    __slots__ = ("trace_data", "has_more")
    TRACE_DATA_FIELD_NUMBER: _ClassVar[int]
    HAS_MORE_FIELD_NUMBER: _ClassVar[int]
    trace_data: bytes
    has_more: bool
    def __init__(self, trace_data: _Optional[bytes] = ..., has_more: _Optional[bool] = ...) -> None: ...

class GuestTraceRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GuestTraceResult(_message.Message):
    __slots__ = ("trace_data",)
    TRACE_DATA_FIELD_NUMBER: _ClassVar[int]
    trace_data: bytes
    def __init__(self, trace_data: _Optional[bytes] = ...) -> None: ...

class CompactGuestProcessesMemoryRequest(_message.Message):
    __slots__ = ("purpose",)
    class Purpose(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        PURPOSE_UNSPECIFIED: _ClassVar[CompactGuestProcessesMemoryRequest.Purpose]
        PURPOSE_PREPARE_IDLING: _ClassVar[CompactGuestProcessesMemoryRequest.Purpose]
        PURPOSE_PREPARE_LAUNCHING_GAME: _ClassVar[CompactGuestProcessesMemoryRequest.Purpose]
    PURPOSE_UNSPECIFIED: CompactGuestProcessesMemoryRequest.Purpose
    PURPOSE_PREPARE_IDLING: CompactGuestProcessesMemoryRequest.Purpose
    PURPOSE_PREPARE_LAUNCHING_GAME: CompactGuestProcessesMemoryRequest.Purpose
    PURPOSE_FIELD_NUMBER: _ClassVar[int]
    purpose: CompactGuestProcessesMemoryRequest.Purpose
    def __init__(self, purpose: _Optional[_Union[CompactGuestProcessesMemoryRequest.Purpose, str]] = ...) -> None: ...

class CreateShortcutsRequest(_message.Message):
    __slots__ = ("package_name", "title", "shortcut_type")
    class ShortcutType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        SHORTCUT_TYPE_UNKNOWN: _ClassVar[CreateShortcutsRequest.ShortcutType]
        SHORTCUT_TYPE_START_MENU: _ClassVar[CreateShortcutsRequest.ShortcutType]
        SHORTCUT_TYPE_DESKTOP: _ClassVar[CreateShortcutsRequest.ShortcutType]
    SHORTCUT_TYPE_UNKNOWN: CreateShortcutsRequest.ShortcutType
    SHORTCUT_TYPE_START_MENU: CreateShortcutsRequest.ShortcutType
    SHORTCUT_TYPE_DESKTOP: CreateShortcutsRequest.ShortcutType
    PACKAGE_NAME_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    SHORTCUT_TYPE_FIELD_NUMBER: _ClassVar[int]
    package_name: str
    title: str
    shortcut_type: _containers.RepeatedScalarFieldContainer[CreateShortcutsRequest.ShortcutType]
    def __init__(self, package_name: _Optional[str] = ..., title: _Optional[str] = ..., shortcut_type: _Optional[_Iterable[_Union[CreateShortcutsRequest.ShortcutType, str]]] = ...) -> None: ...

class ChangeNotificationSettingsRequest(_message.Message):
    __slots__ = ("changed_notification_settings",)
    CHANGED_NOTIFICATION_SETTINGS_FIELD_NUMBER: _ClassVar[int]
    changed_notification_settings: _containers.RepeatedCompositeFieldContainer[_notification_settings_pb2.NotificationSetting]
    def __init__(self, changed_notification_settings: _Optional[_Iterable[_Union[_notification_settings_pb2.NotificationSetting, _Mapping]]] = ...) -> None: ...

class UpdateNotificationSettingsRequest(_message.Message):
    __slots__ = ("notification_settings_state", "is_windows_notification_setting_enabled")
    NOTIFICATION_SETTINGS_STATE_FIELD_NUMBER: _ClassVar[int]
    IS_WINDOWS_NOTIFICATION_SETTING_ENABLED_FIELD_NUMBER: _ClassVar[int]
    notification_settings_state: _notification_settings_pb2.NotificationSettingsState
    is_windows_notification_setting_enabled: bool
    def __init__(self, notification_settings_state: _Optional[_Union[_notification_settings_pb2.NotificationSettingsState, _Mapping]] = ..., is_windows_notification_setting_enabled: _Optional[bool] = ...) -> None: ...

class RefreshWindowsNotificationSettingRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class AllowForegroundWindowRequest(_message.Message):
    __slots__ = ("window_handle",)
    WINDOW_HANDLE_FIELD_NUMBER: _ClassVar[int]
    window_handle: int
    def __init__(self, window_handle: _Optional[int] = ...) -> None: ...

class AndroidNotificationRequest(_message.Message):
    __slots__ = ("notification", "user_id")
    NOTIFICATION_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    notification: _containers.RepeatedCompositeFieldContainer[AndroidNotification]
    user_id: _shared_pb2.AndroidUserId
    def __init__(self, notification: _Optional[_Iterable[_Union[AndroidNotification, _Mapping]]] = ..., user_id: _Optional[_Union[_shared_pb2.AndroidUserId, _Mapping]] = ...) -> None: ...

class AndroidNotification(_message.Message):
    __slots__ = ("event_type", "notification_key", "package_name", "timestamp_ms", "title", "text", "trial_expiration_time_ms", "target_game_package_name")
    class EventType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        UNKNOWN: _ClassVar[AndroidNotification.EventType]
        NOTIFY_NOTIFICATION_POSTED: _ClassVar[AndroidNotification.EventType]
        NOTIFY_NOTIFICATION_REMOVED: _ClassVar[AndroidNotification.EventType]
        NOTIFY_RANKING_UPDATED: _ClassVar[AndroidNotification.EventType]
    UNKNOWN: AndroidNotification.EventType
    NOTIFY_NOTIFICATION_POSTED: AndroidNotification.EventType
    NOTIFY_NOTIFICATION_REMOVED: AndroidNotification.EventType
    NOTIFY_RANKING_UPDATED: AndroidNotification.EventType
    EVENT_TYPE_FIELD_NUMBER: _ClassVar[int]
    NOTIFICATION_KEY_FIELD_NUMBER: _ClassVar[int]
    PACKAGE_NAME_FIELD_NUMBER: _ClassVar[int]
    TIMESTAMP_MS_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    TRIAL_EXPIRATION_TIME_MS_FIELD_NUMBER: _ClassVar[int]
    TARGET_GAME_PACKAGE_NAME_FIELD_NUMBER: _ClassVar[int]
    event_type: AndroidNotification.EventType
    notification_key: str
    package_name: str
    timestamp_ms: int
    title: str
    text: str
    trial_expiration_time_ms: int
    target_game_package_name: str
    def __init__(self, event_type: _Optional[_Union[AndroidNotification.EventType, str]] = ..., notification_key: _Optional[str] = ..., package_name: _Optional[str] = ..., timestamp_ms: _Optional[int] = ..., title: _Optional[str] = ..., text: _Optional[str] = ..., trial_expiration_time_ms: _Optional[int] = ..., target_game_package_name: _Optional[str] = ...) -> None: ...

class AndroidNotificationAction(_message.Message):
    __slots__ = ("package_name", "notification_response", "user_id")
    PACKAGE_NAME_FIELD_NUMBER: _ClassVar[int]
    NOTIFICATION_RESPONSE_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    package_name: str
    notification_response: NotificationResponse
    user_id: _shared_pb2.AndroidUserId
    def __init__(self, package_name: _Optional[str] = ..., notification_response: _Optional[_Union[NotificationResponse, _Mapping]] = ..., user_id: _Optional[_Union[_shared_pb2.AndroidUserId, _Mapping]] = ...) -> None: ...

class NotificationResponse(_message.Message):
    __slots__ = ("response_type",)
    class ResponseType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        UNKNOWN: _ClassVar[NotificationResponse.ResponseType]
        MUTE: _ClassVar[NotificationResponse.ResponseType]
        UNMUTE: _ClassVar[NotificationResponse.ResponseType]
    UNKNOWN: NotificationResponse.ResponseType
    MUTE: NotificationResponse.ResponseType
    UNMUTE: NotificationResponse.ResponseType
    RESPONSE_TYPE_FIELD_NUMBER: _ClassVar[int]
    response_type: NotificationResponse.ResponseType
    def __init__(self, response_type: _Optional[_Union[NotificationResponse.ResponseType, str]] = ...) -> None: ...

class SetContinuationDeepLinkRequest(_message.Message):
    __slots__ = ("continuation_deep_link",)
    CONTINUATION_DEEP_LINK_FIELD_NUMBER: _ClassVar[int]
    continuation_deep_link: str
    def __init__(self, continuation_deep_link: _Optional[str] = ...) -> None: ...

class UpdateWindowsClipboardRequest(_message.Message):
    __slots__ = ("mime_type", "clipboard_data")
    MIME_TYPE_FIELD_NUMBER: _ClassVar[int]
    CLIPBOARD_DATA_FIELD_NUMBER: _ClassVar[int]
    mime_type: MimeType
    clipboard_data: bytes
    def __init__(self, mime_type: _Optional[_Union[MimeType, str]] = ..., clipboard_data: _Optional[bytes] = ...) -> None: ...

class UpdateAndroidClipboardRequest(_message.Message):
    __slots__ = ("mime_type", "clipboard_data")
    MIME_TYPE_FIELD_NUMBER: _ClassVar[int]
    CLIPBOARD_DATA_FIELD_NUMBER: _ClassVar[int]
    mime_type: MimeType
    clipboard_data: bytes
    def __init__(self, mime_type: _Optional[_Union[MimeType, str]] = ..., clipboard_data: _Optional[bytes] = ...) -> None: ...

class SwitchInstanceRequest(_message.Message):
    __slots__ = ("instance_id",)
    INSTANCE_ID_FIELD_NUMBER: _ClassVar[int]
    instance_id: str
    def __init__(self, instance_id: _Optional[str] = ...) -> None: ...

class VsyncState(_message.Message):
    __slots__ = ("vsync_period_ns",)
    VSYNC_PERIOD_NS_FIELD_NUMBER: _ClassVar[int]
    vsync_period_ns: int
    def __init__(self, vsync_period_ns: _Optional[int] = ...) -> None: ...

class SetGuestVsyncRequest(_message.Message):
    __slots__ = ("vsync_period_ns",)
    VSYNC_PERIOD_NS_FIELD_NUMBER: _ClassVar[int]
    vsync_period_ns: int
    def __init__(self, vsync_period_ns: _Optional[int] = ...) -> None: ...

class ChangeCursorRequest(_message.Message):
    __slots__ = ("cursor_type",)
    CURSOR_TYPE_FIELD_NUMBER: _ClassVar[int]
    cursor_type: _shared_pb2.CursorType
    def __init__(self, cursor_type: _Optional[_Union[_shared_pb2.CursorType, str]] = ...) -> None: ...

class UpdateProfileInfoRequest(_message.Message):
    __slots__ = ("instance_id", "gamer_tag", "avatar_image_url")
    INSTANCE_ID_FIELD_NUMBER: _ClassVar[int]
    GAMER_TAG_FIELD_NUMBER: _ClassVar[int]
    AVATAR_IMAGE_URL_FIELD_NUMBER: _ClassVar[int]
    instance_id: str
    gamer_tag: str
    avatar_image_url: str
    def __init__(self, instance_id: _Optional[str] = ..., gamer_tag: _Optional[str] = ..., avatar_image_url: _Optional[str] = ...) -> None: ...

class UpdateSidebarStateRequest(_message.Message):
    __slots__ = ("host_display_id", "update", "timestamp_ms")
    HOST_DISPLAY_ID_FIELD_NUMBER: _ClassVar[int]
    UPDATE_FIELD_NUMBER: _ClassVar[int]
    TIMESTAMP_MS_FIELD_NUMBER: _ClassVar[int]
    host_display_id: int
    update: SidebarStateUpdate
    timestamp_ms: int
    def __init__(self, host_display_id: _Optional[int] = ..., update: _Optional[_Union[SidebarStateUpdate, _Mapping]] = ..., timestamp_ms: _Optional[int] = ...) -> None: ...

class SidebarStateUpdate(_message.Message):
    __slots__ = ("volume_setting", "game_control_hints_button_state", "sidebar_visibility")
    VOLUME_SETTING_FIELD_NUMBER: _ClassVar[int]
    GAME_CONTROL_HINTS_BUTTON_STATE_FIELD_NUMBER: _ClassVar[int]
    SIDEBAR_VISIBILITY_FIELD_NUMBER: _ClassVar[int]
    volume_setting: _shared_pb2.GameSetting.VolumeSetting
    game_control_hints_button_state: _shared_pb2.ToggleButtonState
    sidebar_visibility: SidebarState.SidebarVisibility
    def __init__(self, volume_setting: _Optional[_Union[_shared_pb2.GameSetting.VolumeSetting, _Mapping]] = ..., game_control_hints_button_state: _Optional[_Union[_shared_pb2.ToggleButtonState, _Mapping]] = ..., sidebar_visibility: _Optional[_Union[SidebarState.SidebarVisibility, str]] = ...) -> None: ...

class SidebarState(_message.Message):
    __slots__ = ("volume_setting", "sidebar_visibility", "game_control_hints_button_state", "user_profile")
    class SidebarVisibility(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        SIDEBAR_VISIBILITY_UNKNOWN: _ClassVar[SidebarState.SidebarVisibility]
        SIDEBAR_VISIBILITY_NOT_VISIBLE: _ClassVar[SidebarState.SidebarVisibility]
        SIDEBAR_VISIBILITY_VISIBLE: _ClassVar[SidebarState.SidebarVisibility]
    SIDEBAR_VISIBILITY_UNKNOWN: SidebarState.SidebarVisibility
    SIDEBAR_VISIBILITY_NOT_VISIBLE: SidebarState.SidebarVisibility
    SIDEBAR_VISIBILITY_VISIBLE: SidebarState.SidebarVisibility
    VOLUME_SETTING_FIELD_NUMBER: _ClassVar[int]
    SIDEBAR_VISIBILITY_FIELD_NUMBER: _ClassVar[int]
    GAME_CONTROL_HINTS_BUTTON_STATE_FIELD_NUMBER: _ClassVar[int]
    USER_PROFILE_FIELD_NUMBER: _ClassVar[int]
    volume_setting: _shared_pb2.GameSetting.VolumeSetting
    sidebar_visibility: SidebarState.SidebarVisibility
    game_control_hints_button_state: _shared_pb2.ToggleButtonState
    user_profile: _shared_pb2.UserProfile
    def __init__(self, volume_setting: _Optional[_Union[_shared_pb2.GameSetting.VolumeSetting, _Mapping]] = ..., sidebar_visibility: _Optional[_Union[SidebarState.SidebarVisibility, str]] = ..., game_control_hints_button_state: _Optional[_Union[_shared_pb2.ToggleButtonState, _Mapping]] = ..., user_profile: _Optional[_Union[_shared_pb2.UserProfile, _Mapping]] = ...) -> None: ...

class ProcessSidebarUserActionRequest(_message.Message):
    __slots__ = ("host_display_id", "action", "timestamp_ms")
    HOST_DISPLAY_ID_FIELD_NUMBER: _ClassVar[int]
    ACTION_FIELD_NUMBER: _ClassVar[int]
    TIMESTAMP_MS_FIELD_NUMBER: _ClassVar[int]
    host_display_id: int
    action: _kiwi_emulator_gui_library_pb2.SidebarUserAction
    timestamp_ms: int
    def __init__(self, host_display_id: _Optional[int] = ..., action: _Optional[_Union[_kiwi_emulator_gui_library_pb2.SidebarUserAction, _Mapping]] = ..., timestamp_ms: _Optional[int] = ...) -> None: ...

class ShowOverlaySubpageRequest(_message.Message):
    __slots__ = ("guest_display_id", "exit_game", "edit_visual_settings", "edit_game_controls", "timestamp_ms")
    GUEST_DISPLAY_ID_FIELD_NUMBER: _ClassVar[int]
    EXIT_GAME_FIELD_NUMBER: _ClassVar[int]
    EDIT_VISUAL_SETTINGS_FIELD_NUMBER: _ClassVar[int]
    EDIT_GAME_CONTROLS_FIELD_NUMBER: _ClassVar[int]
    TIMESTAMP_MS_FIELD_NUMBER: _ClassVar[int]
    guest_display_id: int
    exit_game: _kiwi_emulator_gui_library_pb2.ExitGame
    edit_visual_settings: _kiwi_emulator_gui_library_pb2.EditVisualSettings
    edit_game_controls: _kiwi_emulator_gui_library_pb2.EditGameControls
    timestamp_ms: int
    def __init__(self, guest_display_id: _Optional[int] = ..., exit_game: _Optional[_Union[_kiwi_emulator_gui_library_pb2.ExitGame, _Mapping]] = ..., edit_visual_settings: _Optional[_Union[_kiwi_emulator_gui_library_pb2.EditVisualSettings, _Mapping]] = ..., edit_game_controls: _Optional[_Union[_kiwi_emulator_gui_library_pb2.EditGameControls, _Mapping]] = ..., timestamp_ms: _Optional[int] = ...) -> None: ...

class SetSecureEnvConfigRequest(_message.Message):
    __slots__ = ("encryption_key", "enable_secure_env_key")
    ENCRYPTION_KEY_FIELD_NUMBER: _ClassVar[int]
    ENABLE_SECURE_ENV_KEY_FIELD_NUMBER: _ClassVar[int]
    encryption_key: bytes
    enable_secure_env_key: bool
    def __init__(self, encryption_key: _Optional[bytes] = ..., enable_secure_env_key: _Optional[bool] = ...) -> None: ...

class SecureEnvState(_message.Message):
    __slots__ = ("win_km_error_code", "dpapi_last_error_code", "win_km_error_source", "sek_status_code")
    class ErrorSource(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        ERROR_SOURCE_UNKNOWN: _ClassVar[SecureEnvState.ErrorSource]
        ERROR_SOURCE_ENCRYPTION: _ClassVar[SecureEnvState.ErrorSource]
        ERROR_SOURCE_DECRYPTION: _ClassVar[SecureEnvState.ErrorSource]
    ERROR_SOURCE_UNKNOWN: SecureEnvState.ErrorSource
    ERROR_SOURCE_ENCRYPTION: SecureEnvState.ErrorSource
    ERROR_SOURCE_DECRYPTION: SecureEnvState.ErrorSource
    WIN_KM_ERROR_CODE_FIELD_NUMBER: _ClassVar[int]
    DPAPI_LAST_ERROR_CODE_FIELD_NUMBER: _ClassVar[int]
    WIN_KM_ERROR_SOURCE_FIELD_NUMBER: _ClassVar[int]
    SEK_STATUS_CODE_FIELD_NUMBER: _ClassVar[int]
    win_km_error_code: int
    dpapi_last_error_code: int
    win_km_error_source: SecureEnvState.ErrorSource
    sek_status_code: int
    def __init__(self, win_km_error_code: _Optional[int] = ..., dpapi_last_error_code: _Optional[int] = ..., win_km_error_source: _Optional[_Union[SecureEnvState.ErrorSource, str]] = ..., sek_status_code: _Optional[int] = ...) -> None: ...

class PointsAcquisitionInformation(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class AndroidEmulatorAcquisitionInformation(_message.Message):
    __slots__ = ("android_device_id",)
    ANDROID_DEVICE_ID_FIELD_NUMBER: _ClassVar[int]
    android_device_id: str
    def __init__(self, android_device_id: _Optional[str] = ...) -> None: ...

class PurchaseWindowOptions(_message.Message):
    __slots__ = ("source_pid", "source_window_handle")
    SOURCE_PID_FIELD_NUMBER: _ClassVar[int]
    SOURCE_WINDOW_HANDLE_FIELD_NUMBER: _ClassVar[int]
    source_pid: int
    source_window_handle: int
    def __init__(self, source_pid: _Optional[int] = ..., source_window_handle: _Optional[int] = ...) -> None: ...

class PreparePurchaseRequest(_message.Message):
    __slots__ = ("source_pid",)
    SOURCE_PID_FIELD_NUMBER: _ClassVar[int]
    source_pid: int
    def __init__(self, source_pid: _Optional[int] = ...) -> None: ...

class LaunchPurchaseRequest(_message.Message):
    __slots__ = ("item_id", "item_type", "offer_id", "points_acquisition_information", "purchase_window_options", "android_emulator_acquisition_information", "user_id")
    ITEM_ID_FIELD_NUMBER: _ClassVar[int]
    ITEM_TYPE_FIELD_NUMBER: _ClassVar[int]
    OFFER_ID_FIELD_NUMBER: _ClassVar[int]
    POINTS_ACQUISITION_INFORMATION_FIELD_NUMBER: _ClassVar[int]
    PURCHASE_WINDOW_OPTIONS_FIELD_NUMBER: _ClassVar[int]
    ANDROID_EMULATOR_ACQUISITION_INFORMATION_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    item_id: str
    item_type: int
    offer_id: str
    points_acquisition_information: PointsAcquisitionInformation
    purchase_window_options: PurchaseWindowOptions
    android_emulator_acquisition_information: AndroidEmulatorAcquisitionInformation
    user_id: _shared_pb2.AndroidUserId
    def __init__(self, item_id: _Optional[str] = ..., item_type: _Optional[int] = ..., offer_id: _Optional[str] = ..., points_acquisition_information: _Optional[_Union[PointsAcquisitionInformation, _Mapping]] = ..., purchase_window_options: _Optional[_Union[PurchaseWindowOptions, _Mapping]] = ..., android_emulator_acquisition_information: _Optional[_Union[AndroidEmulatorAcquisitionInformation, _Mapping]] = ..., user_id: _Optional[_Union[_shared_pb2.AndroidUserId, _Mapping]] = ...) -> None: ...

class ProcessPurchaseCompletionRequest(_message.Message):
    __slots__ = ("item_id", "item_type", "purchase_result", "post_purchase_action", "user_id")
    class PurchaseResult(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        PURCHASE_RESULT_UNKNOWN: _ClassVar[ProcessPurchaseCompletionRequest.PurchaseResult]
        PURCHASE_RESULT_SUCCESS: _ClassVar[ProcessPurchaseCompletionRequest.PurchaseResult]
        PURCHASE_RESULT_USER_CANCELLED: _ClassVar[ProcessPurchaseCompletionRequest.PurchaseResult]
        PURCHASE_RESULT_ITEM_UNAVAILABLE: _ClassVar[ProcessPurchaseCompletionRequest.PurchaseResult]
        PURCHASE_RESULT_ITEM_ALREADY_OWNED: _ClassVar[ProcessPurchaseCompletionRequest.PurchaseResult]
        PURCHASE_RESULT_NETWORK_ERROR: _ClassVar[ProcessPurchaseCompletionRequest.PurchaseResult]
        PURCHASE_RESULT_USER_TOKEN_NOT_FOUND: _ClassVar[ProcessPurchaseCompletionRequest.PurchaseResult]
        PURCHASE_RESULT_NO_ACTIVE_APP_SESSION: _ClassVar[ProcessPurchaseCompletionRequest.PurchaseResult]
        PURCHASE_RESULT_USER_NOT_AUTHENTICATED: _ClassVar[ProcessPurchaseCompletionRequest.PurchaseResult]
        PURCHASE_RESULT_USER_TOKEN_INVALID: _ClassVar[ProcessPurchaseCompletionRequest.PurchaseResult]
    PURCHASE_RESULT_UNKNOWN: ProcessPurchaseCompletionRequest.PurchaseResult
    PURCHASE_RESULT_SUCCESS: ProcessPurchaseCompletionRequest.PurchaseResult
    PURCHASE_RESULT_USER_CANCELLED: ProcessPurchaseCompletionRequest.PurchaseResult
    PURCHASE_RESULT_ITEM_UNAVAILABLE: ProcessPurchaseCompletionRequest.PurchaseResult
    PURCHASE_RESULT_ITEM_ALREADY_OWNED: ProcessPurchaseCompletionRequest.PurchaseResult
    PURCHASE_RESULT_NETWORK_ERROR: ProcessPurchaseCompletionRequest.PurchaseResult
    PURCHASE_RESULT_USER_TOKEN_NOT_FOUND: ProcessPurchaseCompletionRequest.PurchaseResult
    PURCHASE_RESULT_NO_ACTIVE_APP_SESSION: ProcessPurchaseCompletionRequest.PurchaseResult
    PURCHASE_RESULT_USER_NOT_AUTHENTICATED: ProcessPurchaseCompletionRequest.PurchaseResult
    PURCHASE_RESULT_USER_TOKEN_INVALID: ProcessPurchaseCompletionRequest.PurchaseResult
    class PostPurchaseAction(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        POST_PURCHASE_ACTION_UNSPECIFIED: _ClassVar[ProcessPurchaseCompletionRequest.PostPurchaseAction]
        POST_PURCHASE_ACTION_NONE: _ClassVar[ProcessPurchaseCompletionRequest.PostPurchaseAction]
        POST_PURCHASE_ACTION_TRIGGER_INSTALL_AND_SHORTCUT_CREATION: _ClassVar[ProcessPurchaseCompletionRequest.PostPurchaseAction]
    POST_PURCHASE_ACTION_UNSPECIFIED: ProcessPurchaseCompletionRequest.PostPurchaseAction
    POST_PURCHASE_ACTION_NONE: ProcessPurchaseCompletionRequest.PostPurchaseAction
    POST_PURCHASE_ACTION_TRIGGER_INSTALL_AND_SHORTCUT_CREATION: ProcessPurchaseCompletionRequest.PostPurchaseAction
    ITEM_ID_FIELD_NUMBER: _ClassVar[int]
    ITEM_TYPE_FIELD_NUMBER: _ClassVar[int]
    PURCHASE_RESULT_FIELD_NUMBER: _ClassVar[int]
    POST_PURCHASE_ACTION_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    item_id: str
    item_type: int
    purchase_result: ProcessPurchaseCompletionRequest.PurchaseResult
    post_purchase_action: ProcessPurchaseCompletionRequest.PostPurchaseAction
    user_id: _shared_pb2.AndroidUserId
    def __init__(self, item_id: _Optional[str] = ..., item_type: _Optional[int] = ..., purchase_result: _Optional[_Union[ProcessPurchaseCompletionRequest.PurchaseResult, str]] = ..., post_purchase_action: _Optional[_Union[ProcessPurchaseCompletionRequest.PostPurchaseAction, str]] = ..., user_id: _Optional[_Union[_shared_pb2.AndroidUserId, _Mapping]] = ...) -> None: ...

class GuestUseKiwiMouseRequest(_message.Message):
    __slots__ = ("guest_display_id",)
    GUEST_DISPLAY_ID_FIELD_NUMBER: _ClassVar[int]
    guest_display_id: int
    def __init__(self, guest_display_id: _Optional[int] = ...) -> None: ...

class GetInstallLocationInfoRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class UpdateInstallLocationInfoRequest(_message.Message):
    __slots__ = ("install_location_space_info", "error_message")
    class InstallLocationSpaceInfo(_message.Message):
        __slots__ = ("volume_id", "total_space_bytes", "free_space_bytes")
        VOLUME_ID_FIELD_NUMBER: _ClassVar[int]
        TOTAL_SPACE_BYTES_FIELD_NUMBER: _ClassVar[int]
        FREE_SPACE_BYTES_FIELD_NUMBER: _ClassVar[int]
        volume_id: _shared_pb2.VolumeId
        total_space_bytes: int
        free_space_bytes: int
        def __init__(self, volume_id: _Optional[_Union[_shared_pb2.VolumeId, _Mapping]] = ..., total_space_bytes: _Optional[int] = ..., free_space_bytes: _Optional[int] = ...) -> None: ...
    INSTALL_LOCATION_SPACE_INFO_FIELD_NUMBER: _ClassVar[int]
    ERROR_MESSAGE_FIELD_NUMBER: _ClassVar[int]
    install_location_space_info: _containers.RepeatedCompositeFieldContainer[UpdateInstallLocationInfoRequest.InstallLocationSpaceInfo]
    error_message: str
    def __init__(self, install_location_space_info: _Optional[_Iterable[_Union[UpdateInstallLocationInfoRequest.InstallLocationSpaceInfo, _Mapping]]] = ..., error_message: _Optional[str] = ...) -> None: ...

class SharpeningFilterRequest(_message.Message):
    __slots__ = ("host_display_id", "enabled")
    HOST_DISPLAY_ID_FIELD_NUMBER: _ClassVar[int]
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    host_display_id: int
    enabled: bool
    def __init__(self, host_display_id: _Optional[int] = ..., enabled: _Optional[bool] = ...) -> None: ...

class SharedMemoryTraceRequest(_message.Message):
    __slots__ = ("target_process_id",)
    TARGET_PROCESS_ID_FIELD_NUMBER: _ClassVar[int]
    target_process_id: int
    def __init__(self, target_process_id: _Optional[int] = ...) -> None: ...

class SharedMemoryTraceResponse(_message.Message):
    __slots__ = ("shm_handle", "raw_wsaprotocol_info_struct", "shm_key")
    SHM_HANDLE_FIELD_NUMBER: _ClassVar[int]
    RAW_WSAPROTOCOL_INFO_STRUCT_FIELD_NUMBER: _ClassVar[int]
    SHM_KEY_FIELD_NUMBER: _ClassVar[int]
    shm_handle: int
    raw_wsaprotocol_info_struct: bytes
    shm_key: str
    def __init__(self, shm_handle: _Optional[int] = ..., raw_wsaprotocol_info_struct: _Optional[bytes] = ..., shm_key: _Optional[str] = ...) -> None: ...

class StartEmulatorInstallRequest(_message.Message):
    __slots__ = ("user_requesting_relaunch",)
    USER_REQUESTING_RELAUNCH_FIELD_NUMBER: _ClassVar[int]
    user_requesting_relaunch: bool
    def __init__(self, user_requesting_relaunch: _Optional[bool] = ...) -> None: ...

class FilePickerRequest(_message.Message):
    __slots__ = ("mime_type", "request_id", "user_id", "package_name")
    MIME_TYPE_FIELD_NUMBER: _ClassVar[int]
    REQUEST_ID_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    PACKAGE_NAME_FIELD_NUMBER: _ClassVar[int]
    mime_type: str
    request_id: str
    user_id: _shared_pb2.AndroidUserId
    package_name: str
    def __init__(self, mime_type: _Optional[str] = ..., request_id: _Optional[str] = ..., user_id: _Optional[_Union[_shared_pb2.AndroidUserId, _Mapping]] = ..., package_name: _Optional[str] = ...) -> None: ...

class FilePickerSuccessResult(_message.Message):
    __slots__ = ("file_name",)
    FILE_NAME_FIELD_NUMBER: _ClassVar[int]
    file_name: str
    def __init__(self, file_name: _Optional[str] = ...) -> None: ...

class FilePickerFailureResult(_message.Message):
    __slots__ = ("error_code",)
    class ErrorCode(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        UNSPECIFIED: _ClassVar[FilePickerFailureResult.ErrorCode]
        USER_CANCELLED: _ClassVar[FilePickerFailureResult.ErrorCode]
        ACCESS_DENIED: _ClassVar[FilePickerFailureResult.ErrorCode]
        INVALID_FILE: _ClassVar[FilePickerFailureResult.ErrorCode]
        INTERNAL: _ClassVar[FilePickerFailureResult.ErrorCode]
        UNSUPPORTED_MIME_TYPE: _ClassVar[FilePickerFailureResult.ErrorCode]
    UNSPECIFIED: FilePickerFailureResult.ErrorCode
    USER_CANCELLED: FilePickerFailureResult.ErrorCode
    ACCESS_DENIED: FilePickerFailureResult.ErrorCode
    INVALID_FILE: FilePickerFailureResult.ErrorCode
    INTERNAL: FilePickerFailureResult.ErrorCode
    UNSUPPORTED_MIME_TYPE: FilePickerFailureResult.ErrorCode
    ERROR_CODE_FIELD_NUMBER: _ClassVar[int]
    error_code: FilePickerFailureResult.ErrorCode
    def __init__(self, error_code: _Optional[_Union[FilePickerFailureResult.ErrorCode, str]] = ...) -> None: ...

class FilePickerResponse(_message.Message):
    __slots__ = ("request_id", "success_result", "failure_result", "user_id")
    REQUEST_ID_FIELD_NUMBER: _ClassVar[int]
    SUCCESS_RESULT_FIELD_NUMBER: _ClassVar[int]
    FAILURE_RESULT_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    request_id: str
    success_result: FilePickerSuccessResult
    failure_result: FilePickerFailureResult
    user_id: _shared_pb2.AndroidUserId
    def __init__(self, request_id: _Optional[str] = ..., success_result: _Optional[_Union[FilePickerSuccessResult, _Mapping]] = ..., failure_result: _Optional[_Union[FilePickerFailureResult, _Mapping]] = ..., user_id: _Optional[_Union[_shared_pb2.AndroidUserId, _Mapping]] = ...) -> None: ...

class PrepareFileForAndroidRequest(_message.Message):
    __slots__ = ("request_id", "user_id")
    REQUEST_ID_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    request_id: str
    user_id: _shared_pb2.AndroidUserId
    def __init__(self, request_id: _Optional[str] = ..., user_id: _Optional[_Union[_shared_pb2.AndroidUserId, _Mapping]] = ...) -> None: ...

class PrepareFileForAndroidResponse(_message.Message):
    __slots__ = ("request_id", "success", "user_id")
    REQUEST_ID_FIELD_NUMBER: _ClassVar[int]
    SUCCESS_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    request_id: str
    success: bool
    user_id: _shared_pb2.AndroidUserId
    def __init__(self, request_id: _Optional[str] = ..., success: _Optional[bool] = ..., user_id: _Optional[_Union[_shared_pb2.AndroidUserId, _Mapping]] = ...) -> None: ...
