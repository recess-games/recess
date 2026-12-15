"""Facts about this host: CPU, architecture, memory, GPU."""

import platform
import re
from dataclasses import dataclass
from pathlib import Path

ARM64_MACHINES = ("aarch64", "arm64")
MIB = 1024 * 1024
GIB = 1024 * MIB


@dataclass(frozen=True)
class CpuInfo:
    vendor: str  # vendor_id, e.g. "AuthenticAMD"; "" when the kernel doesn't report one (ARM)
    physical_cores: int
    logical_cores: int
    family: int | None = None  # "cpu family"
    model: int | None = None
    flags: frozenset[str] = (  # "flags" plus "vmx flags" (Intel puts ept there too)
        frozenset()
    )


@dataclass(frozen=True)
class MachineInfo:
    cpu: CpuInfo
    arch: str  # platform.machine(), e.g. "x86_64", "aarch64"
    initial_clock_mhz: int | None
    max_clock_mhz: int | None
    memory_bytes: int | None  # MemTotal: what the OS can use
    installed_memory_mb: int | None  # what the tier counts
    vram_bytes: int | None


def parse_cpuinfo(text: str) -> CpuInfo:
    """Parse /proc/cpuinfo. Physical cores are the unique (physical id, core id) pairs, or the
    logical count when the kernel omits them."""
    blocks = []
    for chunk in text.split("\n\n"):
        fields = {}
        for line in chunk.splitlines():
            key, sep, value = line.partition(":")
            if sep:
                fields[key.strip()] = value.strip()
        if "processor" in fields:
            blocks.append(fields)

    logical = len(blocks)
    vendor = blocks[0].get("vendor_id", "") if blocks else ""

    if blocks and all("physical id" in b and "core id" in b for b in blocks):
        physical = len({(b["physical id"], b["core id"]) for b in blocks})
    else:
        physical = logical

    first = blocks[0] if blocks else {}
    flags = frozenset(first.get("flags", "").split()) | frozenset(
        first.get("vmx flags", "").split()
    )

    return CpuInfo(
        vendor=vendor,
        physical_cores=physical,
        logical_cores=logical,
        family=_int_or_none(first.get("cpu family")),
        model=_int_or_none(first.get("model")),
        flags=flags,
    )


def parse_meminfo(text: str) -> int | None:
    """MemTotal from /proc/meminfo, in bytes. The kernel's "kB" means KiB."""
    match = re.search(r"^MemTotal:\s+(\d+)\s+kB$", text, re.MULTILINE)
    return int(match.group(1)) * 1024 if match else None


def read_installed_memory_mb(memory_dir: Path) -> int | None:
    """Installed memory in MB, from /sys/devices/system/memory. The tier counts installed memory,
    and MemTotal would put an 8 GB machine under the 8192 MB line."""
    block_text = _read_text(memory_dir / "block_size_bytes")
    if block_text is None:
        return None
    try:
        block_size = int(block_text.strip(), 16)
    except ValueError:
        return None
    blocks = [d for d in memory_dir.glob("memory*") if re.fullmatch(r"memory\d+", d.name)]
    online = sum(1 for d in blocks if (_read_text(d / "online") or "1").strip() == "1")
    return block_size * online // MIB if online else None


def installed_memory_from_memtotal(memtotal_bytes: int) -> int:
    """Fallback when sysfs has no memory blocks: MemTotal rounded up to a whole GiB, in MB."""
    return -(-memtotal_bytes // GIB) * GIB // MIB


def read_cpufreq(cpu_dir: Path) -> tuple[int | None, int | None]:
    """(initial, max) clock in MHz from a cpufreq directory. Initial is the nominal speed:
    base_frequency where the driver has it, else cpuinfo_max_freq."""
    max_mhz = _read_khz(cpu_dir / "cpuinfo_max_freq")
    base_mhz = _read_khz(cpu_dir / "base_frequency")
    return (base_mhz if base_mhz is not None else max_mhz), max_mhz


def read_vram(drm_dir: Path) -> int | None:
    """The largest VRAM of any DRM card, in bytes. Only amdgpu exposes it."""
    sizes = []
    for card in drm_dir.glob("card*"):
        if not re.fullmatch(r"card\d+", card.name):  # skip connectors like card1-DP-1
            continue
        size = _read_int(card / "device" / "mem_info_vram_total")
        if size is not None:
            sizes.append(size)
    return max(sizes, default=None)


def is_arm64(arch: str) -> bool:
    """True when the host runs ARM code natively. Linux says aarch64, macOS/BSD say arm64."""
    return arch.lower() in ARM64_MACHINES


def has_houdini(arch: str, arm_translation: bool | None) -> bool:
    """True when the host is ARM based, or Android translates ARM code (libhoudini or
    libndk_translation; None: not known yet, so no)."""
    return is_arm64(arch) or arm_translation is True


def read_machine(root: Path = Path("/"), arch: str | None = None) -> MachineInfo:
    """Read everything from the live system. Fields the system doesn't have are None."""
    cpu = parse_cpuinfo((root / "proc/cpuinfo").read_text())
    initial, max_mhz = read_cpufreq(root / "sys/devices/system/cpu/cpu0/cpufreq")
    meminfo = _read_text(root / "proc/meminfo")
    memtotal = parse_meminfo(meminfo) if meminfo is not None else None
    installed = read_installed_memory_mb(root / "sys/devices/system/memory")
    if installed is None and memtotal is not None:
        installed = installed_memory_from_memtotal(memtotal)
    return MachineInfo(
        cpu=cpu,
        arch=arch if arch is not None else platform.machine(),
        initial_clock_mhz=initial,
        max_clock_mhz=max_mhz,
        memory_bytes=memtotal,
        installed_memory_mb=installed,
        vram_bytes=read_vram(root / "sys/class/drm"),
    )


def _int_or_none(text: str | None) -> int | None:
    try:
        return int(text) if text is not None else None
    except ValueError:
        return None


def _read_text(path: Path) -> str | None:
    try:
        return path.read_text()
    except OSError:
        return None


def _read_int(path: Path) -> int | None:
    text = _read_text(path)
    try:
        return int(text.strip()) if text is not None else None
    except ValueError:
        return None


def _read_khz(path: Path) -> int | None:
    khz = _read_int(path)
    return khz // 1000 if khz is not None else None
