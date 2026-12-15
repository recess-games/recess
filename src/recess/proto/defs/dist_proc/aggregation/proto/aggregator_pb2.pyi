from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf.internal import python_message as _python_message
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class AggregatorType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    AGGREGATOR_TYPE_UNSPECIFIED: _ClassVar[AggregatorType]
    SUM: _ClassVar[AggregatorType]
    RESERVOIR_SAMPLE: _ClassVar[AggregatorType]
    MP_QUANTILE: _ClassVar[AggregatorType]
    BOOTSTRAP_SUM: _ClassVar[AggregatorType]
    MAX: _ClassVar[AggregatorType]
    MIN: _ClassVar[AggregatorType]
    SET: _ClassVar[AggregatorType]
    WEIGHTED_SAMPLE: _ClassVar[AggregatorType]
    MINCOUNT_UNIQUE: _ClassVar[AggregatorType]
    HYPERLOGLOG_UNIQUE: _ClassVar[AggregatorType]
    CMS_MOST_FREQUENT: _ClassVar[AggregatorType]
    VARIANCE: _ClassVar[AggregatorType]
    HYPERLOGLOG_PLUS_UNIQUE: _ClassVar[AggregatorType]
    KLL_QUANTILES: _ClassVar[AggregatorType]
    FAST_AGMS_JOIN: _ClassVar[AggregatorType]
    KHYPERLOGLOG: _ClassVar[AggregatorType]
    WEIGHTED_VARIANCE: _ClassVar[AggregatorType]
    IBLT: _ClassVar[AggregatorType]
    HYPERLOGLOG_DIM_UNIQUE: _ClassVar[AggregatorType]
    HYPERMINHASH: _ClassVar[AggregatorType]
    D3A_UNIQUE: _ClassVar[AggregatorType]
    D4M_QUANTILES: _ClassVar[AggregatorType]
    FREQUENCY_COUNTING: _ClassVar[AggregatorType]
    XCF_UNIQUES_BY_FREQUENCY: _ClassVar[AggregatorType]
    XCF_ANON_WRAPPER: _ClassVar[AggregatorType]
    XCI_UNIQUES: _ClassVar[AggregatorType]
    XCI_ANON_WRAPPER: _ClassVar[AggregatorType]
    CMS_MOST_FREQUENT_PACKED_ENCODING: _ClassVar[AggregatorType]
AGGREGATOR_TYPE_UNSPECIFIED: AggregatorType
SUM: AggregatorType
RESERVOIR_SAMPLE: AggregatorType
MP_QUANTILE: AggregatorType
BOOTSTRAP_SUM: AggregatorType
MAX: AggregatorType
MIN: AggregatorType
SET: AggregatorType
WEIGHTED_SAMPLE: AggregatorType
MINCOUNT_UNIQUE: AggregatorType
HYPERLOGLOG_UNIQUE: AggregatorType
CMS_MOST_FREQUENT: AggregatorType
VARIANCE: AggregatorType
HYPERLOGLOG_PLUS_UNIQUE: AggregatorType
KLL_QUANTILES: AggregatorType
FAST_AGMS_JOIN: AggregatorType
KHYPERLOGLOG: AggregatorType
WEIGHTED_VARIANCE: AggregatorType
IBLT: AggregatorType
HYPERLOGLOG_DIM_UNIQUE: AggregatorType
HYPERMINHASH: AggregatorType
D3A_UNIQUE: AggregatorType
D4M_QUANTILES: AggregatorType
FREQUENCY_COUNTING: AggregatorType
XCF_UNIQUES_BY_FREQUENCY: AggregatorType
XCF_ANON_WRAPPER: AggregatorType
XCI_UNIQUES: AggregatorType
XCI_ANON_WRAPPER: AggregatorType
CMS_MOST_FREQUENT_PACKED_ENCODING: AggregatorType

class AggregatorStateProto(_message.Message):
    __slots__ = ("type", "num_values", "encoding_version", "value_type")
    Extensions: _python_message._ExtensionDict
    TYPE_FIELD_NUMBER: _ClassVar[int]
    NUM_VALUES_FIELD_NUMBER: _ClassVar[int]
    ENCODING_VERSION_FIELD_NUMBER: _ClassVar[int]
    VALUE_TYPE_FIELD_NUMBER: _ClassVar[int]
    type: AggregatorType
    num_values: int
    encoding_version: int
    value_type: int
    def __init__(self, type: _Optional[_Union[AggregatorType, str]] = ..., num_values: _Optional[int] = ..., encoding_version: _Optional[int] = ..., value_type: _Optional[int] = ...) -> None: ...
