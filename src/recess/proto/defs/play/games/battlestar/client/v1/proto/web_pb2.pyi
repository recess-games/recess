from recess.proto.defs.logs.proto.wireless.android.play.battlestar import battlestar_records_pb2 as _battlestar_records_pb2
from recess.proto.defs.play.games.battlestar.client.v1.proto import local_state_pb2 as _local_state_pb2
from recess.proto.defs.play.games.battlestar.client.v1.proto import notification_settings_pb2 as _notification_settings_pb2
from recess.proto.defs.play.games.battlestar.shared.v1.proto import shared_pb2 as _shared_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class WebRequest(_message.Message):
    __slots__ = ("update_local_state_request", "open_deep_link_request", "user_settings_state", "open_post_game_survey_request", "update_session_invariants_request", "update_notification_settings_state_request", "update_library_state_request", "invalidate_cache_request", "process_purchase_completion_request", "update_install_location_info_request")
    UPDATE_LOCAL_STATE_REQUEST_FIELD_NUMBER: _ClassVar[int]
    OPEN_DEEP_LINK_REQUEST_FIELD_NUMBER: _ClassVar[int]
    USER_SETTINGS_STATE_FIELD_NUMBER: _ClassVar[int]
    OPEN_POST_GAME_SURVEY_REQUEST_FIELD_NUMBER: _ClassVar[int]
    UPDATE_SESSION_INVARIANTS_REQUEST_FIELD_NUMBER: _ClassVar[int]
    UPDATE_NOTIFICATION_SETTINGS_STATE_REQUEST_FIELD_NUMBER: _ClassVar[int]
    UPDATE_LIBRARY_STATE_REQUEST_FIELD_NUMBER: _ClassVar[int]
    INVALIDATE_CACHE_REQUEST_FIELD_NUMBER: _ClassVar[int]
    PROCESS_PURCHASE_COMPLETION_REQUEST_FIELD_NUMBER: _ClassVar[int]
    UPDATE_INSTALL_LOCATION_INFO_REQUEST_FIELD_NUMBER: _ClassVar[int]
    update_local_state_request: UpdateLocalStateRequest
    open_deep_link_request: OpenDeepLinkRequest
    user_settings_state: _shared_pb2.UserSettingsState
    open_post_game_survey_request: OpenPostGameSurveyRequest
    update_session_invariants_request: UpdateSessionInvariantsRequest
    update_notification_settings_state_request: UpdateNotificationSettingsStateRequest
    update_library_state_request: UpdateLibraryStateRequest
    invalidate_cache_request: InvalidateCacheRequest
    process_purchase_completion_request: ProcessPurchaseCompletionRequest
    update_install_location_info_request: UpdateInstallLocationInfoRequest
    def __init__(self, update_local_state_request: _Optional[_Union[UpdateLocalStateRequest, _Mapping]] = ..., open_deep_link_request: _Optional[_Union[OpenDeepLinkRequest, _Mapping]] = ..., user_settings_state: _Optional[_Union[_shared_pb2.UserSettingsState, _Mapping]] = ..., open_post_game_survey_request: _Optional[_Union[OpenPostGameSurveyRequest, _Mapping]] = ..., update_session_invariants_request: _Optional[_Union[UpdateSessionInvariantsRequest, _Mapping]] = ..., update_notification_settings_state_request: _Optional[_Union[UpdateNotificationSettingsStateRequest, _Mapping]] = ..., update_library_state_request: _Optional[_Union[UpdateLibraryStateRequest, _Mapping]] = ..., invalidate_cache_request: _Optional[_Union[InvalidateCacheRequest, _Mapping]] = ..., process_purchase_completion_request: _Optional[_Union[ProcessPurchaseCompletionRequest, _Mapping]] = ..., update_install_location_info_request: _Optional[_Union[UpdateInstallLocationInfoRequest, _Mapping]] = ...) -> None: ...

class UpdateLocalStateRequest(_message.Message):
    __slots__ = ("local_state",)
    LOCAL_STATE_FIELD_NUMBER: _ClassVar[int]
    local_state: _local_state_pb2.LocalState
    def __init__(self, local_state: _Optional[_Union[_local_state_pb2.LocalState, _Mapping]] = ...) -> None: ...

class UpdateSessionInvariantsRequest(_message.Message):
    __slots__ = ("session_invariants",)
    SESSION_INVARIANTS_FIELD_NUMBER: _ClassVar[int]
    session_invariants: _battlestar_records_pb2.SessionInvariants
    def __init__(self, session_invariants: _Optional[_Union[_battlestar_records_pb2.SessionInvariants, _Mapping]] = ...) -> None: ...

class OpenDeepLinkRequest(_message.Message):
    __slots__ = ("deep_link_url",)
    DEEP_LINK_URL_FIELD_NUMBER: _ClassVar[int]
    deep_link_url: str
    def __init__(self, deep_link_url: _Optional[str] = ...) -> None: ...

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

class UpdateNotificationSettingsStateRequest(_message.Message):
    __slots__ = ("notification_settings_state", "is_windows_notification_setting_enabled")
    NOTIFICATION_SETTINGS_STATE_FIELD_NUMBER: _ClassVar[int]
    IS_WINDOWS_NOTIFICATION_SETTING_ENABLED_FIELD_NUMBER: _ClassVar[int]
    notification_settings_state: _notification_settings_pb2.NotificationSettingsState
    is_windows_notification_setting_enabled: bool
    def __init__(self, notification_settings_state: _Optional[_Union[_notification_settings_pb2.NotificationSettingsState, _Mapping]] = ..., is_windows_notification_setting_enabled: _Optional[bool] = ...) -> None: ...

class UpdateLibraryStateRequest(_message.Message):
    __slots__ = ("library_state",)
    LIBRARY_STATE_FIELD_NUMBER: _ClassVar[int]
    library_state: _local_state_pb2.LibraryState
    def __init__(self, library_state: _Optional[_Union[_local_state_pb2.LibraryState, _Mapping]] = ...) -> None: ...

class InvalidateCacheRequest(_message.Message):
    __slots__ = ("invalidate_game_item_cache_request",)
    INVALIDATE_GAME_ITEM_CACHE_REQUEST_FIELD_NUMBER: _ClassVar[int]
    invalidate_game_item_cache_request: InvalidateGameItemCacheRequest
    def __init__(self, invalidate_game_item_cache_request: _Optional[_Union[InvalidateGameItemCacheRequest, _Mapping]] = ...) -> None: ...

class InvalidateGameItemCacheRequest(_message.Message):
    __slots__ = ("package_name",)
    PACKAGE_NAME_FIELD_NUMBER: _ClassVar[int]
    package_name: str
    def __init__(self, package_name: _Optional[str] = ...) -> None: ...

class ProcessPurchaseCompletionRequest(_message.Message):
    __slots__ = ("item_id", "item_type", "purchase_result", "post_purchase_action")
    class PurchaseResult(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        PURCHASE_RESULT_UNKNOWN: _ClassVar[ProcessPurchaseCompletionRequest.PurchaseResult]
        PURCHASE_RESULT_SUCCESS: _ClassVar[ProcessPurchaseCompletionRequest.PurchaseResult]
        PURCHASE_RESULT_USER_CANCELLED: _ClassVar[ProcessPurchaseCompletionRequest.PurchaseResult]
        PURCHASE_RESULT_ITEM_UNAVAILABLE: _ClassVar[ProcessPurchaseCompletionRequest.PurchaseResult]
        PURCHASE_RESULT_ITEM_ALREADY_OWNED: _ClassVar[ProcessPurchaseCompletionRequest.PurchaseResult]
        PURCHASE_RESULT_NETWORK_ERROR: _ClassVar[ProcessPurchaseCompletionRequest.PurchaseResult]
    PURCHASE_RESULT_UNKNOWN: ProcessPurchaseCompletionRequest.PurchaseResult
    PURCHASE_RESULT_SUCCESS: ProcessPurchaseCompletionRequest.PurchaseResult
    PURCHASE_RESULT_USER_CANCELLED: ProcessPurchaseCompletionRequest.PurchaseResult
    PURCHASE_RESULT_ITEM_UNAVAILABLE: ProcessPurchaseCompletionRequest.PurchaseResult
    PURCHASE_RESULT_ITEM_ALREADY_OWNED: ProcessPurchaseCompletionRequest.PurchaseResult
    PURCHASE_RESULT_NETWORK_ERROR: ProcessPurchaseCompletionRequest.PurchaseResult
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
    item_id: str
    item_type: int
    purchase_result: ProcessPurchaseCompletionRequest.PurchaseResult
    post_purchase_action: ProcessPurchaseCompletionRequest.PostPurchaseAction
    def __init__(self, item_id: _Optional[str] = ..., item_type: _Optional[int] = ..., purchase_result: _Optional[_Union[ProcessPurchaseCompletionRequest.PurchaseResult, str]] = ..., post_purchase_action: _Optional[_Union[ProcessPurchaseCompletionRequest.PostPurchaseAction, str]] = ...) -> None: ...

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
