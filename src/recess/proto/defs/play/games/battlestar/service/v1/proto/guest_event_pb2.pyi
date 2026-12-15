from recess.proto.defs.logs.proto.wireless.android.play.battlestar import battlestar_records_pb2 as _battlestar_records_pb2
from recess.proto.defs.play.games.battlestar.logging import event_codes_pb2 as _event_codes_pb2
from recess.proto.defs.play.games.battlestar.shared.v1.proto import shared_pb2 as _shared_pb2
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class GuestLogEvent(_message.Message):
    __slots__ = ("event_code", "crash_details", "android_version", "package_version", "java_exception_info", "native_android_report", "subject", "sig", "crash_type", "kmsg_info", "anr_info", "watchdog_info", "perfetto_info", "metrics_recorder_message", "mem_info", "boot_failure_logs", "tombstone_report", "user_id")
    class MetricsRecorderMessage(_message.Message):
        __slots__ = ("package_name", "event_descriptor", "metric_value", "record_details")
        PACKAGE_NAME_FIELD_NUMBER: _ClassVar[int]
        EVENT_DESCRIPTOR_FIELD_NUMBER: _ClassVar[int]
        METRIC_VALUE_FIELD_NUMBER: _ClassVar[int]
        RECORD_DETAILS_FIELD_NUMBER: _ClassVar[int]
        package_name: str
        event_descriptor: int
        metric_value: int
        record_details: _battlestar_records_pb2.RecordDetails
        def __init__(self, package_name: _Optional[str] = ..., event_descriptor: _Optional[int] = ..., metric_value: _Optional[int] = ..., record_details: _Optional[_Union[_battlestar_records_pb2.RecordDetails, _Mapping]] = ...) -> None: ...
    EVENT_CODE_FIELD_NUMBER: _ClassVar[int]
    CRASH_DETAILS_FIELD_NUMBER: _ClassVar[int]
    ANDROID_VERSION_FIELD_NUMBER: _ClassVar[int]
    PACKAGE_VERSION_FIELD_NUMBER: _ClassVar[int]
    JAVA_EXCEPTION_INFO_FIELD_NUMBER: _ClassVar[int]
    NATIVE_ANDROID_REPORT_FIELD_NUMBER: _ClassVar[int]
    SUBJECT_FIELD_NUMBER: _ClassVar[int]
    SIG_FIELD_NUMBER: _ClassVar[int]
    CRASH_TYPE_FIELD_NUMBER: _ClassVar[int]
    KMSG_INFO_FIELD_NUMBER: _ClassVar[int]
    ANR_INFO_FIELD_NUMBER: _ClassVar[int]
    WATCHDOG_INFO_FIELD_NUMBER: _ClassVar[int]
    PERFETTO_INFO_FIELD_NUMBER: _ClassVar[int]
    METRICS_RECORDER_MESSAGE_FIELD_NUMBER: _ClassVar[int]
    MEM_INFO_FIELD_NUMBER: _ClassVar[int]
    BOOT_FAILURE_LOGS_FIELD_NUMBER: _ClassVar[int]
    TOMBSTONE_REPORT_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    event_code: _event_codes_pb2.BattlestarEventCode
    crash_details: _battlestar_records_pb2.CrashDetails
    android_version: str
    package_version: str
    java_exception_info: str
    native_android_report: str
    subject: str
    sig: str
    crash_type: str
    kmsg_info: str
    anr_info: str
    watchdog_info: str
    perfetto_info: bytes
    metrics_recorder_message: GuestLogEvent.MetricsRecorderMessage
    mem_info: str
    boot_failure_logs: str
    tombstone_report: str
    user_id: _shared_pb2.AndroidUserId
    def __init__(self, event_code: _Optional[_Union[_event_codes_pb2.BattlestarEventCode, str]] = ..., crash_details: _Optional[_Union[_battlestar_records_pb2.CrashDetails, _Mapping]] = ..., android_version: _Optional[str] = ..., package_version: _Optional[str] = ..., java_exception_info: _Optional[str] = ..., native_android_report: _Optional[str] = ..., subject: _Optional[str] = ..., sig: _Optional[str] = ..., crash_type: _Optional[str] = ..., kmsg_info: _Optional[str] = ..., anr_info: _Optional[str] = ..., watchdog_info: _Optional[str] = ..., perfetto_info: _Optional[bytes] = ..., metrics_recorder_message: _Optional[_Union[GuestLogEvent.MetricsRecorderMessage, _Mapping]] = ..., mem_info: _Optional[str] = ..., boot_failure_logs: _Optional[str] = ..., tombstone_report: _Optional[str] = ..., user_id: _Optional[_Union[_shared_pb2.AndroidUserId, _Mapping]] = ...) -> None: ...
