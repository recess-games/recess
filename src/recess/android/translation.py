"""Whether Android can run ARM code (libhoudini or libndk_translation)."""

ARM_ABIS = frozenset({"arm64-v8a", "armeabi-v7a", "armeabi"})


def arm_translation(bridge: str, abilist: str) -> bool | None:
    """From ro.dalvik.vm.native.bridge and ro.product.cpu.abilist: True with a native bridge
    or an ARM ABI listed, False without, None while the ABI list is empty (the properties
    aren't loaded yet)."""
    abis = {abi.strip() for abi in abilist.split(",") if abi.strip()}
    if not abis:
        return None
    bridge = bridge.strip()
    return bool(bridge and bridge != "0") or bool(abis & ARM_ABIS)
