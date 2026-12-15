"""The battlestar-client-context header: what the store is told about this client."""

import base64

from recess import constants
from recess.core.encoding import b64url
from recess.core.machine import MachineInfo
from recess.core.tier import Tier
from recess.proto.defs.play.games.battlestar.client.v1.proto import (
    client_context_pb2,
    machine_tier_pb2,
)
from recess.proto.defs.play.games.battlestar.shared.v1.proto import (
    performance_characteristics_stripped_pb2 as perf_pb2,
)
from recess.proto.defs.play.games.battlestar.shared.v1.proto import (
    shared_pb2,
)

# Tier -> the nested enum inside PerformanceCharacteristics (numbers 1-4).
PERF_TIER = {
    Tier.UNSUPPORTED: perf_pb2.PerformanceCharacteristics.MACHINE_TIER_UNSUPPORTED,
    Tier.SILVER: perf_pb2.PerformanceCharacteristics.MACHINE_TIER_SILVER,
    Tier.GOLD: perf_pb2.PerformanceCharacteristics.MACHINE_TIER_GOLD,
    Tier.DIAMOND: perf_pb2.PerformanceCharacteristics.MACHINE_TIER_DIAMOND,
}
# Tier -> the header's enum, field 10 (numbers 1/200/300/400).
HEADER_TIER = {
    Tier.UNSUPPORTED: machine_tier_pb2.MACHINE_TIER_UNSUPPORTED,
    Tier.SILVER: machine_tier_pb2.MACHINE_TIER_SILVER,
    Tier.GOLD: machine_tier_pb2.MACHINE_TIER_GOLD,
    Tier.DIAMOND: machine_tier_pb2.MACHINE_TIER_DIAMOND,
}


def performance_characteristics(
    machine: MachineInfo, tier: Tier
) -> perf_pb2.PerformanceCharacteristics:
    perf = perf_pb2.PerformanceCharacteristics(
        num_physical_cores=machine.cpu.physical_cores,
        num_logical_cores=machine.cpu.logical_cores,
        backend_api_type=perf_pb2.PerformanceCharacteristics.GRAPHICS_API_TYPE_HOST_ANGLE_D3D11,
    )
    if machine.initial_clock_mhz is not None:
        perf.initial_clock_speed_mhz = machine.initial_clock_mhz
    if machine.max_clock_mhz is not None:
        perf.max_clock_speed_mhz = machine.max_clock_mhz
    if machine.vram_bytes is not None:
        perf.gpu_adapter_vram_bytes = machine.vram_bytes
    if tier != Tier.UNKNOWN:
        perf.machine_tier = PERF_TIER[tier]
    return perf


def context_message(
    windows_id: str,
    machine: MachineInfo,
    tier: Tier,
    houdini_support: bool,
    onboarded_accounts: int = 0,
    onboarding_required: bool = True,
    device_id: str = "",
    consistency_token: str = "",
) -> client_context_pb2.BattlestarClientContext:
    ctx = client_context_pb2.BattlestarClientContext(
        version_string=constants.CLIENT_VERSION,
        onboarding_required=onboarding_required,
        cef_version_string=constants.CEF_VERSION_STRING,
        supports_houdini=houdini_support,
        encoded_performance_characteristics=encoded_performance_characteristics(machine, tier),
        battlestar_windows_id=windows_id,
        features=[shared_pb2.BattlestarFeatures.MULTI_ACCOUNT],
        gds_version_string=constants.GDS_VERSION,
    )
    if tier != Tier.UNKNOWN:
        ctx.machine_tier = HEADER_TIER[tier]
    if onboarded_accounts > 0:
        ctx.num_onboarded_accounts = onboarded_accounts
    # LocalState's android_device_info. Without it the store doesn't know the latest version of
    # a game for this device, and never offers an update.
    if android_id := _android_id(device_id):
        ctx.android_id = android_id
    if consistency_token:
        ctx.battlestar_consistency_token = consistency_token
    return ctx


def _android_id(device_id: str) -> int:
    """The decimal device id as an int64: 0 when it isn't a number, capped when it's too big."""
    return min(int(device_id), 2**63 - 1) if device_id.isascii() and device_id.isdigit() else 0


def encoded_performance_characteristics(machine: MachineInfo, tier: Tier) -> str:
    perf = performance_characteristics(machine, tier)
    return base64.b64encode(perf.SerializeToString()).decode()


def build_context(
    windows_id: str,
    machine: MachineInfo,
    tier: Tier,
    houdini_support: bool,
    onboarded_accounts: int = 0,
    onboarding_required: bool = True,
    device_id: str = "",
    consistency_token: str = "",
) -> str:
    """The header's value: base64url of the serialized message."""
    message = context_message(
        windows_id=windows_id,
        machine=machine,
        tier=tier,
        houdini_support=houdini_support,
        onboarded_accounts=onboarded_accounts,
        onboarding_required=onboarding_required,
        device_id=device_id,
        consistency_token=consistency_token,
    )
    return b64url(message.SerializeToString())
