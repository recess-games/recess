from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from typing import ClassVar as _ClassVar

DESCRIPTOR: _descriptor.FileDescriptor

class MachineTier(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    MACHINE_TIER_UNKNOWN: _ClassVar[MachineTier]
    MACHINE_TIER_UNSUPPORTED: _ClassVar[MachineTier]
    MACHINE_TIER_SILVER: _ClassVar[MachineTier]
    MACHINE_TIER_GOLD: _ClassVar[MachineTier]
    MACHINE_TIER_DIAMOND: _ClassVar[MachineTier]
MACHINE_TIER_UNKNOWN: MachineTier
MACHINE_TIER_UNSUPPORTED: MachineTier
MACHINE_TIER_SILVER: MachineTier
MACHINE_TIER_GOLD: MachineTier
MACHINE_TIER_DIAMOND: MachineTier
