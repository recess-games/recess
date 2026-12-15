from recess.proto.defs.play.games.battlestar.shared.v1.proto import shared_pb2 as _shared_pb2
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class SecurityChallenge(_message.Message):
    __slots__ = ("nonce", "output_size", "request", "user_id")
    NONCE_FIELD_NUMBER: _ClassVar[int]
    OUTPUT_SIZE_FIELD_NUMBER: _ClassVar[int]
    REQUEST_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    nonce: str
    output_size: int
    request: bytes
    user_id: _shared_pb2.AndroidUserId
    def __init__(self, nonce: _Optional[str] = ..., output_size: _Optional[int] = ..., request: _Optional[bytes] = ..., user_id: _Optional[_Union[_shared_pb2.AndroidUserId, _Mapping]] = ...) -> None: ...

class SecuritySignal(_message.Message):
    __slots__ = ("nonce", "response", "execution_latency_ns", "status_code", "user_id")
    NONCE_FIELD_NUMBER: _ClassVar[int]
    RESPONSE_FIELD_NUMBER: _ClassVar[int]
    EXECUTION_LATENCY_NS_FIELD_NUMBER: _ClassVar[int]
    STATUS_CODE_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    nonce: str
    response: bytes
    execution_latency_ns: int
    status_code: int
    user_id: _shared_pb2.AndroidUserId
    def __init__(self, nonce: _Optional[str] = ..., response: _Optional[bytes] = ..., execution_latency_ns: _Optional[int] = ..., status_code: _Optional[int] = ..., user_id: _Optional[_Union[_shared_pb2.AndroidUserId, _Mapping]] = ...) -> None: ...
