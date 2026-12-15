from recess.proto.defs.play.games.battlestar.shared.v1.proto import shared_pb2 as _shared_pb2
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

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

class ExitGame(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class EditVisualSettings(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class EditGameControls(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class UpdateVolumeSetting(_message.Message):
    __slots__ = ("volume_setting", "is_dragging_volume_slider")
    VOLUME_SETTING_FIELD_NUMBER: _ClassVar[int]
    IS_DRAGGING_VOLUME_SLIDER_FIELD_NUMBER: _ClassVar[int]
    volume_setting: _shared_pb2.GameSetting.VolumeSetting
    is_dragging_volume_slider: bool
    def __init__(self, volume_setting: _Optional[_Union[_shared_pb2.GameSetting.VolumeSetting, _Mapping]] = ..., is_dragging_volume_slider: _Optional[bool] = ...) -> None: ...

class ReportIssue(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class SidebarUserAction(_message.Message):
    __slots__ = ("exit_game", "set_window_mode", "edit_visual_settings", "edit_game_controls", "show_game_control_hints", "update_volume_setting", "set_sidebar_visibility", "report_issue")
    EXIT_GAME_FIELD_NUMBER: _ClassVar[int]
    SET_WINDOW_MODE_FIELD_NUMBER: _ClassVar[int]
    EDIT_VISUAL_SETTINGS_FIELD_NUMBER: _ClassVar[int]
    EDIT_GAME_CONTROLS_FIELD_NUMBER: _ClassVar[int]
    SHOW_GAME_CONTROL_HINTS_FIELD_NUMBER: _ClassVar[int]
    UPDATE_VOLUME_SETTING_FIELD_NUMBER: _ClassVar[int]
    SET_SIDEBAR_VISIBILITY_FIELD_NUMBER: _ClassVar[int]
    REPORT_ISSUE_FIELD_NUMBER: _ClassVar[int]
    exit_game: ExitGame
    set_window_mode: _shared_pb2.GameSetting.WindowMode
    edit_visual_settings: EditVisualSettings
    edit_game_controls: EditGameControls
    show_game_control_hints: bool
    update_volume_setting: UpdateVolumeSetting
    set_sidebar_visibility: SidebarState.SidebarVisibility
    report_issue: ReportIssue
    def __init__(self, exit_game: _Optional[_Union[ExitGame, _Mapping]] = ..., set_window_mode: _Optional[_Union[_shared_pb2.GameSetting.WindowMode, str]] = ..., edit_visual_settings: _Optional[_Union[EditVisualSettings, _Mapping]] = ..., edit_game_controls: _Optional[_Union[EditGameControls, _Mapping]] = ..., show_game_control_hints: _Optional[bool] = ..., update_volume_setting: _Optional[_Union[UpdateVolumeSetting, _Mapping]] = ..., set_sidebar_visibility: _Optional[_Union[SidebarState.SidebarVisibility, str]] = ..., report_issue: _Optional[_Union[ReportIssue, _Mapping]] = ...) -> None: ...
