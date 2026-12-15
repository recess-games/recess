"""The battlestar-client-context header."""

import base64
import binascii

import pytest

from recess import constants
from recess.core.encoding import b64url_decode
from recess.core.machine import CpuInfo, MachineInfo
from recess.core.tier import Tier
from recess.proto.defs.play.games.battlestar.client.v1.proto import (
    client_context_pb2,
    machine_tier_pb2,
)
from recess.proto.defs.play.games.battlestar.shared.v1.proto import (
    performance_characteristics_stripped_pb2 as perf_pb2,
)
from recess.proto.defs.play.games.battlestar.shared.v1.proto import shared_pb2
from recess.store.context import (
    _android_id,
    build_context,
    context_message,
    performance_characteristics,
)

Context = client_context_pb2.BattlestarClientContext
Perf = perf_pb2.PerformanceCharacteristics
WINDOWS_ID = "3f2b9c1e-7a4d-4e8b-9f02-5c6d7e8f9a0b"


def machine(
    physical: int = 6,
    logical: int = 12,  # SMT: different from physical, so a mix-up shows
    initial: int | None = 3600,
    max_mhz: int | None = 4400,
    vram: int | None = 8 * 1024**3,
) -> MachineInfo:
    return MachineInfo(
        cpu=CpuInfo(vendor="AuthenticAMD", physical_cores=physical, logical_cores=logical),
        arch="x86_64",
        initial_clock_mhz=initial,
        max_clock_mhz=max_mhz,
        memory_bytes=32 * 1024**3,
        installed_memory_mb=32768,
        vram_bytes=vram,
    )


def decode(header: str) -> Context:
    return Context.FromString(b64url_decode(header))


def perf_of(ctx: Context) -> Perf:
    return Perf.FromString(base64.b64decode(ctx.encoded_performance_characteristics, validate=True))


def header(
    tier: Tier = Tier.SILVER,
    houdini_support: bool = False,
    onboarded: int = 0,
    m=None,
    required: bool | None = None,
) -> str:
    # By default the account itself is onboarded exactly when any account is.
    required = onboarded == 0 if required is None else required
    return build_context(WINDOWS_ID, m or machine(), tier, houdini_support, onboarded, required)


def present(msg) -> set[str]:
    return {fd.name for fd, _ in msg.ListFields()}


# --- PerformanceCharacteristics ----------------------------------------------


def test_perf_fields():
    perf = performance_characteristics(machine(), Tier.GOLD)
    assert perf.num_physical_cores == 6
    assert perf.num_logical_cores == 12
    assert perf.initial_clock_speed_mhz == 3600
    assert perf.max_clock_speed_mhz == 4400
    assert perf.gpu_adapter_vram_bytes == 8 * 1024**3
    assert perf.backend_api_type == Perf.GRAPHICS_API_TYPE_HOST_ANGLE_D3D11 == 1


def test_perf_sends_only_spec_fields():
    # 1-4, 7, 9, 10. Not 5 (driver), 6 (memory: unverified), 8 (OS build).
    assert present(performance_characteristics(machine(), Tier.GOLD)) == {
        "num_physical_cores",
        "num_logical_cores",
        "initial_clock_speed_mhz",
        "max_clock_speed_mhz",
        "backend_api_type",
        "gpu_adapter_vram_bytes",
        "machine_tier",
    }


def test_perf_unknown_values_are_absent_not_zero():
    perf = performance_characteristics(machine(initial=None, max_mhz=None, vram=None), Tier.GOLD)
    for name in ("initial_clock_speed_mhz", "max_clock_speed_mhz", "gpu_adapter_vram_bytes"):
        assert not perf.HasField(name), name


@pytest.mark.parametrize(
    ("tier", "number"),
    [(Tier.UNSUPPORTED, 1), (Tier.SILVER, 2), (Tier.GOLD, 3), (Tier.DIAMOND, 4)],
)
def test_perf_tier_uses_1_to_4(tier, number):
    assert performance_characteristics(machine(), tier).machine_tier == number


def test_perf_unknown_tier_is_absent():
    assert not performance_characteristics(machine(), Tier.UNKNOWN).HasField("machine_tier")


# --- context fields ----------------------------------------------------------


def test_fixed_fields():
    ctx = decode(header())
    assert ctx.version_string == constants.CLIENT_VERSION
    assert ctx.cef_version_string == constants.CEF_VERSION_STRING
    assert ctx.gds_version_string == constants.GDS_VERSION
    assert list(ctx.features) == [shared_pb2.BattlestarFeatures.MULTI_ACCOUNT] == [2]


def test_windows_id():
    assert decode(header()).battlestar_windows_id == WINDOWS_ID


def test_fresh_install_fields_exactly():
    # Only once Android is ready: 3 android_id, 6 consistency token. Never set:
    # 7 vulkan, 15 pc_id. 13 only after onboarding.
    assert present(decode(header())) == {
        "version_string",
        "onboarding_required",
        "cef_version_string",
        "supports_houdini",
        "encoded_performance_characteristics",
        "machine_tier",
        "battlestar_windows_id",
        "features",
        "gds_version_string",
    }


@pytest.mark.parametrize("houdini", [True, False])
def test_houdini_is_always_sent(houdini):
    ctx = decode(header(houdini_support=houdini))
    assert ctx.HasField("supports_houdini")
    assert ctx.supports_houdini is houdini


def test_onboarding_required_until_onboarded():
    ctx = decode(header(onboarded=0))
    assert ctx.HasField("onboarding_required") and ctx.onboarding_required is True
    assert not ctx.HasField("num_onboarded_accounts")


@pytest.mark.parametrize("count", [1, 3])
def test_after_onboarding(count):
    ctx = decode(header(onboarded=count))
    assert ctx.HasField("onboarding_required") and ctx.onboarding_required is False
    assert ctx.num_onboarded_accounts == count


def test_new_account_on_an_install_with_onboarded_accounts():
    # Field 2 is about this account; field 13 counts the install's accounts.
    ctx = decode(header(onboarded=1, required=True))
    assert ctx.onboarding_required is True
    assert ctx.num_onboarded_accounts == 1


def test_defaults_are_a_fresh_install():
    ctx = context_message(WINDOWS_ID, machine(), Tier.SILVER, False)
    assert ctx.onboarding_required is True
    assert not ctx.HasField("num_onboarded_accounts")


@pytest.mark.parametrize(
    ("tier", "number"),
    [(Tier.UNSUPPORTED, 1), (Tier.SILVER, 200), (Tier.GOLD, 300), (Tier.DIAMOND, 400)],
)
def test_header_tier_uses_200_300_400(tier, number):
    ctx = decode(header(tier=tier))
    assert ctx.machine_tier == number
    assert perf_of(ctx).machine_tier == {1: 1, 200: 2, 300: 3, 400: 4}[number]


def test_unknown_tier_absent_in_both():
    ctx = decode(header(tier=Tier.UNKNOWN))
    assert not ctx.HasField("machine_tier")
    assert not perf_of(ctx).HasField("machine_tier")


def test_tier_constants_are_the_named_ones():
    ctx = decode(header(tier=Tier.SILVER))
    assert machine_tier_pb2.MachineTier.Name(ctx.machine_tier) == "MACHINE_TIER_SILVER"


def test_field_9_matches_performance_characteristics():
    m = machine()
    ctx = decode(header(tier=Tier.GOLD, m=m))
    assert perf_of(ctx) == performance_characteristics(m, Tier.GOLD)


def test_context_message_matches_header():
    m = machine()
    assert decode(build_context(WINDOWS_ID, m, Tier.GOLD, True, 2)) == context_message(
        WINDOWS_ID, m, Tier.GOLD, True, 2
    )


# --- encodings ---------------------------------------------------------------


def test_header_is_url_safe_base64_without_padding():
    value = header()
    assert set(value) <= set("ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_")


def test_field_9_is_standard_base64():
    ctx = decode(header())
    try:
        base64.b64decode(ctx.encoded_performance_characteristics, validate=True)
    except binascii.Error as e:
        pytest.fail(f"field 9 is not standard base64: {e}")


def test_header_is_deterministic():
    assert header() == header()


def test_golden_bytes():
    # Pins the exact encoding for one input; a change here changes what Google receives.
    ctx = b64url_decode(header(tier=Tier.SILVER, m=machine()))
    perf = bytes.fromhex(
        "0806"  # 1 physical = 6
        "100c"  # 2 logical = 12
        "18901c"  # 3 initial = 3600
        "20b022"  # 4 max = 4400
        "3801"  # 7 backend = HOST_ANGLE_D3D11
        "488080808020"  # 9 vram = 8 GiB
        "5002"  # 10 tier = SILVER (2, the nested numbering)
    )
    expected = (
        b"\n\x0b26.11.949.1"  # 1
        + b"\x10\x01"  # 2 onboarding_required
        + b'"\x37117.1.0+ga287baf+chromium-117.0.5938.62+piper-567611259'  # 4
        + b"@\x00"  # 8 supports_houdini = false
        + b"J"
        + bytes([len(base64.b64encode(perf))])
        + base64.b64encode(perf)  # 9
        + b"P\xc8\x01"  # 10 = 200
        + b"b$"
        + WINDOWS_ID.encode()  # 12
        + b"p\x02"  # 14 MULTI_ACCOUNT
        + b"\x82\x01\x0b26.11.578.0"  # 16
    )
    assert ctx == expected


@pytest.mark.parametrize(
    "device_id, android_id",
    [
        ("", None),
        ("0", None),
        ("not a number", None),
        ("4321", 4321),
        (str(2**63 - 1), 2**63 - 1),
        (str(2**64 - 1), 2**63 - 1),  # capped
    ],
)
def test_android_id_from_the_device_id(device_id, android_id):
    assert _android_id(device_id) == (android_id or 0)
