from recess.proto.defs.play.games.battlestar.shared.v1.proto import shared_pb2 as _shared_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class NotificationSettingsState(_message.Message):
    __slots__ = ("notification_setting",)
    NOTIFICATION_SETTING_FIELD_NUMBER: _ClassVar[int]
    notification_setting: _containers.RepeatedCompositeFieldContainer[NotificationSetting]
    def __init__(self, notification_setting: _Optional[_Iterable[_Union[NotificationSetting, _Mapping]]] = ...) -> None: ...

class NotificationSetting(_message.Message):
    __slots__ = ("category", "setting_state")
    CATEGORY_FIELD_NUMBER: _ClassVar[int]
    SETTING_STATE_FIELD_NUMBER: _ClassVar[int]
    category: _shared_pb2.NotificationCategory
    setting_state: _shared_pb2.NotificationSettingState
    def __init__(self, category: _Optional[_Union[_shared_pb2.NotificationCategory, str]] = ..., setting_state: _Optional[_Union[_shared_pb2.NotificationSettingState, str]] = ...) -> None: ...
