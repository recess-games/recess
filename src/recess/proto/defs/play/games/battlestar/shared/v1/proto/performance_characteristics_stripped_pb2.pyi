from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class PerformanceCharacteristics(_message.Message):
    __slots__ = ("num_physical_cores", "num_logical_cores", "initial_clock_speed_mhz", "max_clock_speed_mhz", "gpu_driver_version", "memory_size_bytes", "backend_api_type", "os_build", "gpu_adapter_vram_bytes", "machine_tier")
    class GraphicsApiType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        GRAPHICS_API_TYPE_UNSPECIFIED: _ClassVar[PerformanceCharacteristics.GraphicsApiType]
        GRAPHICS_API_TYPE_HOST_ANGLE_D3D11: _ClassVar[PerformanceCharacteristics.GraphicsApiType]
        GRAPHICS_API_TYPE_GUEST_ANGLE_VULKAN: _ClassVar[PerformanceCharacteristics.GraphicsApiType]
        GRAPHICS_API_TYPE_NATIVE_VULKAN: _ClassVar[PerformanceCharacteristics.GraphicsApiType]
        GRAPHICS_API_TYPE_NEXUS: _ClassVar[PerformanceCharacteristics.GraphicsApiType]
    GRAPHICS_API_TYPE_UNSPECIFIED: PerformanceCharacteristics.GraphicsApiType
    GRAPHICS_API_TYPE_HOST_ANGLE_D3D11: PerformanceCharacteristics.GraphicsApiType
    GRAPHICS_API_TYPE_GUEST_ANGLE_VULKAN: PerformanceCharacteristics.GraphicsApiType
    GRAPHICS_API_TYPE_NATIVE_VULKAN: PerformanceCharacteristics.GraphicsApiType
    GRAPHICS_API_TYPE_NEXUS: PerformanceCharacteristics.GraphicsApiType
    class MachineTier(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        MACHINE_TIER_UNSPECIFIED: _ClassVar[PerformanceCharacteristics.MachineTier]
        MACHINE_TIER_UNSUPPORTED: _ClassVar[PerformanceCharacteristics.MachineTier]
        MACHINE_TIER_SILVER: _ClassVar[PerformanceCharacteristics.MachineTier]
        MACHINE_TIER_GOLD: _ClassVar[PerformanceCharacteristics.MachineTier]
        MACHINE_TIER_DIAMOND: _ClassVar[PerformanceCharacteristics.MachineTier]
    MACHINE_TIER_UNSPECIFIED: PerformanceCharacteristics.MachineTier
    MACHINE_TIER_UNSUPPORTED: PerformanceCharacteristics.MachineTier
    MACHINE_TIER_SILVER: PerformanceCharacteristics.MachineTier
    MACHINE_TIER_GOLD: PerformanceCharacteristics.MachineTier
    MACHINE_TIER_DIAMOND: PerformanceCharacteristics.MachineTier
    NUM_PHYSICAL_CORES_FIELD_NUMBER: _ClassVar[int]
    NUM_LOGICAL_CORES_FIELD_NUMBER: _ClassVar[int]
    INITIAL_CLOCK_SPEED_MHZ_FIELD_NUMBER: _ClassVar[int]
    MAX_CLOCK_SPEED_MHZ_FIELD_NUMBER: _ClassVar[int]
    GPU_DRIVER_VERSION_FIELD_NUMBER: _ClassVar[int]
    MEMORY_SIZE_BYTES_FIELD_NUMBER: _ClassVar[int]
    BACKEND_API_TYPE_FIELD_NUMBER: _ClassVar[int]
    OS_BUILD_FIELD_NUMBER: _ClassVar[int]
    GPU_ADAPTER_VRAM_BYTES_FIELD_NUMBER: _ClassVar[int]
    MACHINE_TIER_FIELD_NUMBER: _ClassVar[int]
    num_physical_cores: int
    num_logical_cores: int
    initial_clock_speed_mhz: int
    max_clock_speed_mhz: int
    gpu_driver_version: str
    memory_size_bytes: int
    backend_api_type: PerformanceCharacteristics.GraphicsApiType
    os_build: str
    gpu_adapter_vram_bytes: int
    machine_tier: PerformanceCharacteristics.MachineTier
    def __init__(self, num_physical_cores: _Optional[int] = ..., num_logical_cores: _Optional[int] = ..., initial_clock_speed_mhz: _Optional[int] = ..., max_clock_speed_mhz: _Optional[int] = ..., gpu_driver_version: _Optional[str] = ..., memory_size_bytes: _Optional[int] = ..., backend_api_type: _Optional[_Union[PerformanceCharacteristics.GraphicsApiType, str]] = ..., os_build: _Optional[str] = ..., gpu_adapter_vram_bytes: _Optional[int] = ..., machine_tier: _Optional[_Union[PerformanceCharacteristics.MachineTier, str]] = ...) -> None: ...
