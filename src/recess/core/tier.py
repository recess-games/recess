"""The machine tier the store is told: the lower of the CPU's and the memory's, and UNSUPPORTED
on a hard disk. The rules are the official client's, except that the GPU isn't rated.
"""

import os
from collections.abc import Iterable, Mapping
from enum import IntEnum
from pathlib import Path

from recess.core import files
from recess.core.machine import CpuInfo, MachineInfo, read_machine

OVERRIDE_ENV = "RECESS_MACHINE_TIER"
SLAT_FLAGS = frozenset({"ept", "npt"})  # Intel EPT, AMD NPT (RVI)


class Tier(IntEnum):
    """Some messages number tiers 1/200/300/400: convert by name."""

    UNKNOWN = 0
    UNSUPPORTED = 1
    SILVER = 2
    GOLD = 3
    DIAMOND = 4


def tier_min(a: Tier, b: Tier) -> Tier:
    """min() that ignores UNKNOWN."""
    if a == Tier.UNKNOWN:
        return b
    if b == Tier.UNKNOWN:
        return a
    return min(a, b)


# --- CPU ---------------------------------------------------------------------


def cpu_ladder(cpu: CpuInfo) -> Tier:
    cores, logical = cpu.physical_cores, cpu.logical_cores
    if logical >= 12 or cores >= 8:
        return Tier.DIAMOND
    if logical >= 6:
        return Tier.GOLD
    if cores >= 4:
        return Tier.SILVER
    return Tier.UNSUPPORTED


def cpu_generation_supported(cpu: CpuInfo) -> bool:
    """Needs SLAT, and on Intel a Westmere or newer."""
    if not cpu.flags & SLAT_FLAGS:
        return False
    if cpu.family is None or cpu.model is None:
        return True
    return not (cpu.family == 6 and (cpu.model < 37 or cpu.model == 46))


def cpu_tier(cpu: CpuInfo) -> Tier:
    """The ladder, or UNSUPPORTED for a CPU with under 4 cores or of an old generation."""
    if cpu.physical_cores <= 3 or not cpu_generation_supported(cpu):
        return Tier.UNSUPPORTED
    return cpu_ladder(cpu)


# --- memory ------------------------------------------------------------------


def memory_tier(installed_mb: int | None) -> Tier:
    """DIAMOND from 8192 MB, else UNSUPPORTED. Unknown counts as 0."""
    return Tier.DIAMOND if (installed_mb or 0) >= 8192 else Tier.UNSUPPORTED


# --- drives ------------------------------------------------------------------


def mount_source(path: Path, mountinfo: str) -> str | None:
    """The source of the mount holding `path` (longest mount point that contains it)."""
    best, best_len = None, -1
    target = str(path)
    for line in mountinfo.splitlines():
        pre, sep, post = line.partition(" - ")
        fields, tail = pre.split(), post.split()
        if not sep or len(fields) < 5 or len(tail) < 2:
            continue
        point = _unescape_mountinfo(fields[4])
        inside = target == point or target.startswith(point.rstrip("/") + "/")
        if inside and len(point) > best_len:
            best, best_len = tail[1], len(point)
    return best


def block_device(path: Path, mountinfo: str) -> tuple[int, int] | None:
    """(major, minor) of the block device holding `path` (or its nearest existing parent), or
    None. For anonymous devices (btrfs, overlayfs) the mount's source is used."""
    path = path.resolve()
    while not path.exists() and path != path.parent:
        path = path.parent
    try:
        dev = os.stat(path).st_dev
    except OSError:
        return None
    if os.major(dev) != 0:
        return os.major(dev), os.minor(dev)

    source = mount_source(path, mountinfo)
    if not source or not source.startswith("/dev/"):
        return None
    try:
        rdev = os.stat(source).st_rdev
    except OSError:
        return None
    return (os.major(rdev), os.minor(rdev)) if rdev else None


def is_rotational(dev: tuple[int, int], sys_dir: Path = Path("/sys")) -> bool | None:
    """Whether the disk behind a block device is rotational."""
    node = sys_dir / "dev" / "block" / f"{dev[0]}:{dev[1]}"
    try:
        node = node.resolve(strict=True)
    except OSError:
        return None
    if (node / "partition").exists():
        node = node.parent
    try:
        return (node / "queue" / "rotational").read_text().strip() == "1"
    except OSError:
        return None


def on_hdd(
    paths: Iterable[Path],
    sys_dir: Path = Path("/sys"),
    mountinfo: str | None = None,
) -> bool:
    """True if any of `paths` is on a rotational disk. Unknown counts as not an HDD."""
    if mountinfo is None:
        mountinfo = _read_mountinfo()
    for path in paths:
        dev = block_device(path, mountinfo)
        if dev is not None and is_rotational(dev, sys_dir):
            return True
    return False


def default_hdd_paths() -> list[Path]:
    """Where Recess and Android keep their data."""
    return [files.data_dir(), Path("/var/lib/waydroid")]


# --- machine -----------------------------------------------------------------


def machine_tier(cpu: CpuInfo, installed_mb: int | None, hdd: bool) -> Tier:
    if hdd:
        return Tier.UNSUPPORTED
    return tier_min(cpu_tier(cpu), memory_tier(installed_mb))


def parse_override(value: str | None) -> Tier | None:
    """RECESS_MACHINE_TIER: a name (silver, GOLD…) or a Tier value (1-4). Anything else is
    ignored."""
    if not value:
        return None
    value = value.strip()
    if value.isdigit():
        number = int(value)
        return Tier(number) if Tier.UNSUPPORTED <= number <= Tier.DIAMOND else None
    try:
        tier = Tier[value.upper()]
    except KeyError:
        return None
    return tier if tier != Tier.UNKNOWN else None


def assess(
    machine: MachineInfo | None = None,
    hdd_paths: Iterable[Path] | None = None,
    env: Mapping[str, str] = os.environ,
) -> Tier:
    """The tier to report: the override if set, else the rules applied to this machine."""
    override = parse_override(env.get(OVERRIDE_ENV))
    if override is not None:
        return override
    machine = machine if machine is not None else read_machine()
    paths = hdd_paths if hdd_paths is not None else default_hdd_paths()
    return machine_tier(machine.cpu, machine.installed_memory_mb, on_hdd(paths))


def _read_mountinfo() -> str:
    try:
        return Path("/proc/self/mountinfo").read_text()
    except OSError:
        return ""


def _unescape_mountinfo(field: str) -> str:
    """mountinfo escapes space, tab, newline and backslash as \\ooo octal."""
    out, i = [], 0
    while i < len(field):
        if field[i] == "\\" and i + 4 <= len(field) and field[i + 1 : i + 4].isdigit():
            out.append(chr(int(field[i + 1 : i + 4], 8)))
            i += 4
        else:
            out.append(field[i])
            i += 1
    return "".join(out)
