from recess.proto.defs.play.games.battlestar.client.v1.proto import machine_tier_pb2 as _machine_tier_pb2
from recess.proto.defs.play.games.battlestar.shared.v1.proto import shared_pb2 as _shared_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class BattlestarClientContext(_message.Message):
    __slots__ = ("version_string", "onboarding_required", "android_id", "cef_version_string", "battlestar_consistency_token", "supports_vulkan", "supports_houdini", "encoded_performance_characteristics", "machine_tier", "battlestar_windows_id", "num_onboarded_accounts", "features", "pc_id", "gds_version_string")
    VERSION_STRING_FIELD_NUMBER: _ClassVar[int]
    ONBOARDING_REQUIRED_FIELD_NUMBER: _ClassVar[int]
    ANDROID_ID_FIELD_NUMBER: _ClassVar[int]
    CEF_VERSION_STRING_FIELD_NUMBER: _ClassVar[int]
    BATTLESTAR_CONSISTENCY_TOKEN_FIELD_NUMBER: _ClassVar[int]
    SUPPORTS_VULKAN_FIELD_NUMBER: _ClassVar[int]
    SUPPORTS_HOUDINI_FIELD_NUMBER: _ClassVar[int]
    ENCODED_PERFORMANCE_CHARACTERISTICS_FIELD_NUMBER: _ClassVar[int]
    MACHINE_TIER_FIELD_NUMBER: _ClassVar[int]
    BATTLESTAR_WINDOWS_ID_FIELD_NUMBER: _ClassVar[int]
    NUM_ONBOARDED_ACCOUNTS_FIELD_NUMBER: _ClassVar[int]
    FEATURES_FIELD_NUMBER: _ClassVar[int]
    PC_ID_FIELD_NUMBER: _ClassVar[int]
    GDS_VERSION_STRING_FIELD_NUMBER: _ClassVar[int]
    version_string: str
    onboarding_required: bool
    android_id: int
    cef_version_string: str
    battlestar_consistency_token: str
    supports_vulkan: bool
    supports_houdini: bool
    encoded_performance_characteristics: str
    machine_tier: _machine_tier_pb2.MachineTier
    battlestar_windows_id: str
    num_onboarded_accounts: int
    features: _containers.RepeatedScalarFieldContainer[_shared_pb2.BattlestarFeatures.Feature]
    pc_id: str
    gds_version_string: str
    def __init__(self, version_string: _Optional[str] = ..., onboarding_required: _Optional[bool] = ..., android_id: _Optional[int] = ..., cef_version_string: _Optional[str] = ..., battlestar_consistency_token: _Optional[str] = ..., supports_vulkan: _Optional[bool] = ..., supports_houdini: _Optional[bool] = ..., encoded_performance_characteristics: _Optional[str] = ..., machine_tier: _Optional[_Union[_machine_tier_pb2.MachineTier, str]] = ..., battlestar_windows_id: _Optional[str] = ..., num_onboarded_accounts: _Optional[int] = ..., features: _Optional[_Iterable[_Union[_shared_pb2.BattlestarFeatures.Feature, str]]] = ..., pc_id: _Optional[str] = ..., gds_version_string: _Optional[str] = ...) -> None: ...
