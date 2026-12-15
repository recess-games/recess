from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class SystemTheme(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    SYSTEM_THEME_UNSPECIFIED: _ClassVar[SystemTheme]
    SYSTEM_THEME_LIGHT: _ClassVar[SystemTheme]
    SYSTEM_THEME_DARK: _ClassVar[SystemTheme]
    SYSTEM_THEME_HIGH_CONTRAST: _ClassVar[SystemTheme]

class FeedbackEntryPoint(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    FEEDBACK_ENTRY_UNSPECIFIED: _ClassVar[FeedbackEntryPoint]
    FEEDBACK_ENTRY_EMULATOR_SIDEBAR: _ClassVar[FeedbackEntryPoint]

class DesktopShortcutPreference(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    DESKTOP_SHORTCUT_PREFERENCE_UNSPECIFIED: _ClassVar[DesktopShortcutPreference]
    DESKTOP_SHORTCUT_PREFERENCE_ASK_EACH_TIME: _ClassVar[DesktopShortcutPreference]
    DESKTOP_SHORTCUT_PREFERENCE_DISABLED: _ClassVar[DesktopShortcutPreference]
    DESKTOP_SHORTCUT_PREFERENCE_CREATE_AUTOMATICALLY: _ClassVar[DesktopShortcutPreference]

class CursorType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CURSOR_TYPE_UNKNOWN: _ClassVar[CursorType]
    CURSOR_TYPE_DEFAULT: _ClassVar[CursorType]
    CURSOR_TYPE_GREEN_64X64: _ClassVar[CursorType]
    CURSOR_TYPE_WHITE_64X64: _ClassVar[CursorType]

class NotificationCategory(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    NOTIFICATION_CATEGORY_UNKNOWN: _ClassVar[NotificationCategory]
    NOTIFICATION_CATEGORY_REQUIRED: _ClassVar[NotificationCategory]
    NOTIFICATION_CATEGORY_PROMOTIONS: _ClassVar[NotificationCategory]
    NOTIFICATION_CATEGORY_UPDATES_AND_NEWS: _ClassVar[NotificationCategory]
    NOTIFICATION_CATEGORY_USER_ACTIONS: _ClassVar[NotificationCategory]
    NOTIFICATION_CATEGORY_THIRD_PARTY_GAME: _ClassVar[NotificationCategory]

class NotificationSettingState(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    NOTIFICATION_SETTING_STATE_UNKNOWN: _ClassVar[NotificationSettingState]
    NOTIFICATION_SETTING_STATE_ENABLED: _ClassVar[NotificationSettingState]
    NOTIFICATION_SETTING_STATE_DISABLED: _ClassVar[NotificationSettingState]

class ButtonState(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    BUTTON_STATE_UNKNOWN: _ClassVar[ButtonState]
    BUTTON_STATE_NOT_VISIBLE: _ClassVar[ButtonState]
    BUTTON_STATE_VISIBLE_ENABLED: _ClassVar[ButtonState]
    BUTTON_STATE_VISIBLE_DISABLED: _ClassVar[ButtonState]
SYSTEM_THEME_UNSPECIFIED: SystemTheme
SYSTEM_THEME_LIGHT: SystemTheme
SYSTEM_THEME_DARK: SystemTheme
SYSTEM_THEME_HIGH_CONTRAST: SystemTheme
FEEDBACK_ENTRY_UNSPECIFIED: FeedbackEntryPoint
FEEDBACK_ENTRY_EMULATOR_SIDEBAR: FeedbackEntryPoint
DESKTOP_SHORTCUT_PREFERENCE_UNSPECIFIED: DesktopShortcutPreference
DESKTOP_SHORTCUT_PREFERENCE_ASK_EACH_TIME: DesktopShortcutPreference
DESKTOP_SHORTCUT_PREFERENCE_DISABLED: DesktopShortcutPreference
DESKTOP_SHORTCUT_PREFERENCE_CREATE_AUTOMATICALLY: DesktopShortcutPreference
CURSOR_TYPE_UNKNOWN: CursorType
CURSOR_TYPE_DEFAULT: CursorType
CURSOR_TYPE_GREEN_64X64: CursorType
CURSOR_TYPE_WHITE_64X64: CursorType
NOTIFICATION_CATEGORY_UNKNOWN: NotificationCategory
NOTIFICATION_CATEGORY_REQUIRED: NotificationCategory
NOTIFICATION_CATEGORY_PROMOTIONS: NotificationCategory
NOTIFICATION_CATEGORY_UPDATES_AND_NEWS: NotificationCategory
NOTIFICATION_CATEGORY_USER_ACTIONS: NotificationCategory
NOTIFICATION_CATEGORY_THIRD_PARTY_GAME: NotificationCategory
NOTIFICATION_SETTING_STATE_UNKNOWN: NotificationSettingState
NOTIFICATION_SETTING_STATE_ENABLED: NotificationSettingState
NOTIFICATION_SETTING_STATE_DISABLED: NotificationSettingState
BUTTON_STATE_UNKNOWN: ButtonState
BUTTON_STATE_NOT_VISIBLE: ButtonState
BUTTON_STATE_VISIBLE_ENABLED: ButtonState
BUTTON_STATE_VISIBLE_DISABLED: ButtonState

class GameSetting(_message.Message):
    __slots__ = ("package_name", "remove", "speed_bump_disabled", "input_map", "resolution_setting", "volume_setting", "window_mode", "vm_window_mode", "control_hint_canvas_setting", "monitor_handle", "provided_input_map", "fps_cap_setting", "sidebar_visibility", "sharpening_filter_setting", "rejected_input_map_ids", "last_user_custom_input_map", "unsupported_camera_dialog_shown", "user_education_counters", "controls_levelup_reset_done")
    class WindowMode(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        WINDOW_MODE_UNKNOWN: _ClassVar[GameSetting.WindowMode]
        WINDOW_MODE_FULLSCREEN: _ClassVar[GameSetting.WindowMode]
        WINDOW_MODE_WINDOWED: _ClassVar[GameSetting.WindowMode]
    WINDOW_MODE_UNKNOWN: GameSetting.WindowMode
    WINDOW_MODE_FULLSCREEN: GameSetting.WindowMode
    WINDOW_MODE_WINDOWED: GameSetting.WindowMode
    class SidebarVisibility(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        SIDEBAR_VISIBILITY_UNKNOWN: _ClassVar[GameSetting.SidebarVisibility]
        SIDEBAR_VISIBILITY_NOT_VISIBLE: _ClassVar[GameSetting.SidebarVisibility]
        SIDEBAR_VISIBILITY_VISIBLE: _ClassVar[GameSetting.SidebarVisibility]
    SIDEBAR_VISIBILITY_UNKNOWN: GameSetting.SidebarVisibility
    SIDEBAR_VISIBILITY_NOT_VISIBLE: GameSetting.SidebarVisibility
    SIDEBAR_VISIBILITY_VISIBLE: GameSetting.SidebarVisibility
    class ResolutionSetting(_message.Message):
        __slots__ = ("host_display_size", "android_display_size")
        HOST_DISPLAY_SIZE_FIELD_NUMBER: _ClassVar[int]
        ANDROID_DISPLAY_SIZE_FIELD_NUMBER: _ClassVar[int]
        host_display_size: DisplaySize
        android_display_size: DisplaySize
        def __init__(self, host_display_size: _Optional[_Union[DisplaySize, _Mapping]] = ..., android_display_size: _Optional[_Union[DisplaySize, _Mapping]] = ...) -> None: ...
    class VolumeSetting(_message.Message):
        __slots__ = ("volume", "is_muted")
        VOLUME_FIELD_NUMBER: _ClassVar[int]
        IS_MUTED_FIELD_NUMBER: _ClassVar[int]
        volume: float
        is_muted: bool
        def __init__(self, volume: _Optional[float] = ..., is_muted: _Optional[bool] = ...) -> None: ...
    class ControlHintCanvasSetting(_message.Message):
        __slots__ = ("hide_on_start",)
        HIDE_ON_START_FIELD_NUMBER: _ClassVar[int]
        hide_on_start: bool
        def __init__(self, hide_on_start: _Optional[bool] = ...) -> None: ...
    class FpsCapSetting(_message.Message):
        __slots__ = ("fps_cap",)
        FPS_CAP_FIELD_NUMBER: _ClassVar[int]
        fps_cap: int
        def __init__(self, fps_cap: _Optional[int] = ...) -> None: ...
    class SharpeningFilterSetting(_message.Message):
        __slots__ = ("enabled",)
        ENABLED_FIELD_NUMBER: _ClassVar[int]
        enabled: bool
        def __init__(self, enabled: _Optional[bool] = ...) -> None: ...
    class UserEducationCounters(_message.Message):
        __slots__ = ("aspect_ratio_warning_status_card_count", "aspect_ratio_warning_default_controls_count", "default_control_availability_count", "custom_controls_education_count")
        ASPECT_RATIO_WARNING_STATUS_CARD_COUNT_FIELD_NUMBER: _ClassVar[int]
        ASPECT_RATIO_WARNING_DEFAULT_CONTROLS_COUNT_FIELD_NUMBER: _ClassVar[int]
        DEFAULT_CONTROL_AVAILABILITY_COUNT_FIELD_NUMBER: _ClassVar[int]
        CUSTOM_CONTROLS_EDUCATION_COUNT_FIELD_NUMBER: _ClassVar[int]
        aspect_ratio_warning_status_card_count: int
        aspect_ratio_warning_default_controls_count: int
        default_control_availability_count: int
        custom_controls_education_count: int
        def __init__(self, aspect_ratio_warning_status_card_count: _Optional[int] = ..., aspect_ratio_warning_default_controls_count: _Optional[int] = ..., default_control_availability_count: _Optional[int] = ..., custom_controls_education_count: _Optional[int] = ...) -> None: ...
    PACKAGE_NAME_FIELD_NUMBER: _ClassVar[int]
    REMOVE_FIELD_NUMBER: _ClassVar[int]
    SPEED_BUMP_DISABLED_FIELD_NUMBER: _ClassVar[int]
    INPUT_MAP_FIELD_NUMBER: _ClassVar[int]
    RESOLUTION_SETTING_FIELD_NUMBER: _ClassVar[int]
    VOLUME_SETTING_FIELD_NUMBER: _ClassVar[int]
    WINDOW_MODE_FIELD_NUMBER: _ClassVar[int]
    VM_WINDOW_MODE_FIELD_NUMBER: _ClassVar[int]
    CONTROL_HINT_CANVAS_SETTING_FIELD_NUMBER: _ClassVar[int]
    MONITOR_HANDLE_FIELD_NUMBER: _ClassVar[int]
    PROVIDED_INPUT_MAP_FIELD_NUMBER: _ClassVar[int]
    FPS_CAP_SETTING_FIELD_NUMBER: _ClassVar[int]
    SIDEBAR_VISIBILITY_FIELD_NUMBER: _ClassVar[int]
    SHARPENING_FILTER_SETTING_FIELD_NUMBER: _ClassVar[int]
    REJECTED_INPUT_MAP_IDS_FIELD_NUMBER: _ClassVar[int]
    LAST_USER_CUSTOM_INPUT_MAP_FIELD_NUMBER: _ClassVar[int]
    UNSUPPORTED_CAMERA_DIALOG_SHOWN_FIELD_NUMBER: _ClassVar[int]
    USER_EDUCATION_COUNTERS_FIELD_NUMBER: _ClassVar[int]
    CONTROLS_LEVELUP_RESET_DONE_FIELD_NUMBER: _ClassVar[int]
    package_name: str
    remove: bool
    speed_bump_disabled: bool
    input_map: bytes
    resolution_setting: GameSetting.ResolutionSetting
    volume_setting: GameSetting.VolumeSetting
    window_mode: GameSetting.WindowMode
    vm_window_mode: GameSetting.WindowMode
    control_hint_canvas_setting: GameSetting.ControlHintCanvasSetting
    monitor_handle: int
    provided_input_map: bytes
    fps_cap_setting: GameSetting.FpsCapSetting
    sidebar_visibility: GameSetting.SidebarVisibility
    sharpening_filter_setting: GameSetting.SharpeningFilterSetting
    rejected_input_map_ids: _containers.RepeatedScalarFieldContainer[bytes]
    last_user_custom_input_map: bytes
    unsupported_camera_dialog_shown: bool
    user_education_counters: GameSetting.UserEducationCounters
    controls_levelup_reset_done: bool
    def __init__(self, package_name: _Optional[str] = ..., remove: _Optional[bool] = ..., speed_bump_disabled: _Optional[bool] = ..., input_map: _Optional[bytes] = ..., resolution_setting: _Optional[_Union[GameSetting.ResolutionSetting, _Mapping]] = ..., volume_setting: _Optional[_Union[GameSetting.VolumeSetting, _Mapping]] = ..., window_mode: _Optional[_Union[GameSetting.WindowMode, str]] = ..., vm_window_mode: _Optional[_Union[GameSetting.WindowMode, str]] = ..., control_hint_canvas_setting: _Optional[_Union[GameSetting.ControlHintCanvasSetting, _Mapping]] = ..., monitor_handle: _Optional[int] = ..., provided_input_map: _Optional[bytes] = ..., fps_cap_setting: _Optional[_Union[GameSetting.FpsCapSetting, _Mapping]] = ..., sidebar_visibility: _Optional[_Union[GameSetting.SidebarVisibility, str]] = ..., sharpening_filter_setting: _Optional[_Union[GameSetting.SharpeningFilterSetting, _Mapping]] = ..., rejected_input_map_ids: _Optional[_Iterable[bytes]] = ..., last_user_custom_input_map: _Optional[bytes] = ..., unsupported_camera_dialog_shown: _Optional[bool] = ..., user_education_counters: _Optional[_Union[GameSetting.UserEducationCounters, _Mapping]] = ..., controls_levelup_reset_done: _Optional[bool] = ...) -> None: ...

class GameSettingInfo(_message.Message):
    __slots__ = ("game_settings",)
    GAME_SETTINGS_FIELD_NUMBER: _ClassVar[int]
    game_settings: _containers.RepeatedCompositeFieldContainer[GameSetting]
    def __init__(self, game_settings: _Optional[_Iterable[_Union[GameSetting, _Mapping]]] = ...) -> None: ...

class UserSettingsState(_message.Message):
    __slots__ = ("usage_diagnostics_reporting_enabled", "game_auto_update_enabled", "game_setting_info", "battlestar_auto_update_enabled", "desktop_shortcut_preference", "cursor_type", "has_game_session_launched_successfully", "user_id")
    USAGE_DIAGNOSTICS_REPORTING_ENABLED_FIELD_NUMBER: _ClassVar[int]
    GAME_AUTO_UPDATE_ENABLED_FIELD_NUMBER: _ClassVar[int]
    GAME_SETTING_INFO_FIELD_NUMBER: _ClassVar[int]
    BATTLESTAR_AUTO_UPDATE_ENABLED_FIELD_NUMBER: _ClassVar[int]
    DESKTOP_SHORTCUT_PREFERENCE_FIELD_NUMBER: _ClassVar[int]
    CURSOR_TYPE_FIELD_NUMBER: _ClassVar[int]
    HAS_GAME_SESSION_LAUNCHED_SUCCESSFULLY_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    usage_diagnostics_reporting_enabled: bool
    game_auto_update_enabled: bool
    game_setting_info: GameSettingInfo
    battlestar_auto_update_enabled: bool
    desktop_shortcut_preference: DesktopShortcutPreference
    cursor_type: CursorType
    has_game_session_launched_successfully: bool
    user_id: AndroidUserId
    def __init__(self, usage_diagnostics_reporting_enabled: _Optional[bool] = ..., game_auto_update_enabled: _Optional[bool] = ..., game_setting_info: _Optional[_Union[GameSettingInfo, _Mapping]] = ..., battlestar_auto_update_enabled: _Optional[bool] = ..., desktop_shortcut_preference: _Optional[_Union[DesktopShortcutPreference, str]] = ..., cursor_type: _Optional[_Union[CursorType, str]] = ..., has_game_session_launched_successfully: _Optional[bool] = ..., user_id: _Optional[_Union[AndroidUserId, _Mapping]] = ...) -> None: ...

class ChangeUserSettingsRequest(_message.Message):
    __slots__ = ("user_settings", "user_id")
    class UserSetting(_message.Message):
        __slots__ = ("usage_diagnostics_reporting_enabled", "game_auto_update_enabled", "game_setting", "battlestar_auto_update_enabled", "desktop_shortcut_preference", "cursor_type", "has_game_session_launched_successfully")
        USAGE_DIAGNOSTICS_REPORTING_ENABLED_FIELD_NUMBER: _ClassVar[int]
        GAME_AUTO_UPDATE_ENABLED_FIELD_NUMBER: _ClassVar[int]
        GAME_SETTING_FIELD_NUMBER: _ClassVar[int]
        BATTLESTAR_AUTO_UPDATE_ENABLED_FIELD_NUMBER: _ClassVar[int]
        DESKTOP_SHORTCUT_PREFERENCE_FIELD_NUMBER: _ClassVar[int]
        CURSOR_TYPE_FIELD_NUMBER: _ClassVar[int]
        HAS_GAME_SESSION_LAUNCHED_SUCCESSFULLY_FIELD_NUMBER: _ClassVar[int]
        usage_diagnostics_reporting_enabled: bool
        game_auto_update_enabled: bool
        game_setting: GameSetting
        battlestar_auto_update_enabled: bool
        desktop_shortcut_preference: DesktopShortcutPreference
        cursor_type: CursorType
        has_game_session_launched_successfully: bool
        def __init__(self, usage_diagnostics_reporting_enabled: _Optional[bool] = ..., game_auto_update_enabled: _Optional[bool] = ..., game_setting: _Optional[_Union[GameSetting, _Mapping]] = ..., battlestar_auto_update_enabled: _Optional[bool] = ..., desktop_shortcut_preference: _Optional[_Union[DesktopShortcutPreference, str]] = ..., cursor_type: _Optional[_Union[CursorType, str]] = ..., has_game_session_launched_successfully: _Optional[bool] = ...) -> None: ...
    USER_SETTINGS_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    user_settings: _containers.RepeatedCompositeFieldContainer[ChangeUserSettingsRequest.UserSetting]
    user_id: AndroidUserId
    def __init__(self, user_settings: _Optional[_Iterable[_Union[ChangeUserSettingsRequest.UserSetting, _Mapping]]] = ..., user_id: _Optional[_Union[AndroidUserId, _Mapping]] = ...) -> None: ...

class DisplaySize(_message.Message):
    __slots__ = ("width", "height")
    WIDTH_FIELD_NUMBER: _ClassVar[int]
    HEIGHT_FIELD_NUMBER: _ClassVar[int]
    width: int
    height: int
    def __init__(self, width: _Optional[int] = ..., height: _Optional[int] = ...) -> None: ...

class AndroidUserId(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: int
    def __init__(self, id: _Optional[int] = ...) -> None: ...

class ToggleButtonState(_message.Message):
    __slots__ = ("button_state", "is_selected")
    BUTTON_STATE_FIELD_NUMBER: _ClassVar[int]
    IS_SELECTED_FIELD_NUMBER: _ClassVar[int]
    button_state: ButtonState
    is_selected: bool
    def __init__(self, button_state: _Optional[_Union[ButtonState, str]] = ..., is_selected: _Optional[bool] = ...) -> None: ...

class UserProfile(_message.Message):
    __slots__ = ("image_url", "name", "email")
    IMAGE_URL_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    EMAIL_FIELD_NUMBER: _ClassVar[int]
    image_url: str
    name: str
    email: str
    def __init__(self, image_url: _Optional[str] = ..., name: _Optional[str] = ..., email: _Optional[str] = ...) -> None: ...

class BattlestarFeatures(_message.Message):
    __slots__ = ("features",)
    class Feature(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        FEATURE_UNSPECIFIED: _ClassVar[BattlestarFeatures.Feature]
        HOUDINI: _ClassVar[BattlestarFeatures.Feature]
        MULTI_ACCOUNT: _ClassVar[BattlestarFeatures.Feature]
        NO_EMULATOR: _ClassVar[BattlestarFeatures.Feature]
    FEATURE_UNSPECIFIED: BattlestarFeatures.Feature
    HOUDINI: BattlestarFeatures.Feature
    MULTI_ACCOUNT: BattlestarFeatures.Feature
    NO_EMULATOR: BattlestarFeatures.Feature
    FEATURES_FIELD_NUMBER: _ClassVar[int]
    features: _containers.RepeatedScalarFieldContainer[BattlestarFeatures.Feature]
    def __init__(self, features: _Optional[_Iterable[_Union[BattlestarFeatures.Feature, str]]] = ...) -> None: ...

class VolumeId(_message.Message):
    __slots__ = ("volume_id",)
    VOLUME_ID_FIELD_NUMBER: _ClassVar[int]
    volume_id: str
    def __init__(self, volume_id: _Optional[str] = ...) -> None: ...
