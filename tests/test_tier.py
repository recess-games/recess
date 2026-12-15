"""The machine tier: the official rules, from Linux sources, with no GPU table."""

import os
from pathlib import Path

import pytest

from recess.core.machine import CpuInfo, MachineInfo
from recess.core.tier import (
    Tier,
    assess,
    block_device,
    cpu_ladder,
    cpu_tier,
    is_rotational,
    machine_tier,
    memory_tier,
    mount_source,
    on_hdd,
    parse_override,
    tier_min,
)


def cpu(
    cores: int,
    logical: int | None = None,
    *,
    family: int | None = 21,
    model: int | None = 2,
    flags: frozenset[str] = frozenset({"npt"}),
) -> CpuInfo:
    return CpuInfo(
        vendor="AuthenticAMD",
        physical_cores=cores,
        logical_cores=logical if logical is not None else cores,
        family=family,
        model=model,
        flags=flags,
    )


FX8350 = cpu(8)  # the reference machine, as Linux reports it


# --- min ---------------------------------------------------------------------


@pytest.mark.parametrize(
    ("a", "b", "expected"),
    [
        (Tier.SILVER, Tier.DIAMOND, Tier.SILVER),
        (Tier.DIAMOND, Tier.UNSUPPORTED, Tier.UNSUPPORTED),
        (Tier.UNKNOWN, Tier.GOLD, Tier.GOLD),  # Unknown is ignored, not lowest
        (Tier.GOLD, Tier.UNKNOWN, Tier.GOLD),
        (Tier.UNKNOWN, Tier.UNKNOWN, Tier.UNKNOWN),
    ],
)
def test_tier_min(a, b, expected):
    assert tier_min(a, b) == expected


def test_official_numbering():
    # HardwareAssessor.Tier; also PerformanceCharacteristics.machine_tier (not the header's field 10).
    assert [int(t) for t in Tier] == [0, 1, 2, 3, 4]


# --- CPU ---------------------------------------------------------------------


@pytest.mark.parametrize(
    ("cores", "logical", "expected"),
    [
        (8, 8, Tier.DIAMOND),  # C >= 8
        (6, 12, Tier.DIAMOND),  # L >= 12
        (6, 11, Tier.GOLD),
        (4, 8, Tier.GOLD),  # the FX-8350 as Windows reports it
        (6, 6, Tier.GOLD),  # L >= 6
        (4, 5, Tier.SILVER),
        (4, 4, Tier.SILVER),  # the 4-vCPU VM
        (3, 6, Tier.GOLD),  # the ladder alone; the core-count failure is separate
        (3, 3, Tier.UNSUPPORTED),
    ],
)
def test_cpu_ladder(cores, logical, expected):
    assert cpu_ladder(cpu(cores, logical)) == expected


@pytest.mark.parametrize("cores", [0, 1, 2, 3])
def test_cpu_too_few_cores_is_unsupported_even_with_threads(cores):
    # NotEnoughPhysicalCores / PhysicalCoreCountNotPerformant override the ladder.
    assert cpu_tier(cpu(cores, 16)) == Tier.UNSUPPORTED


def test_cpu_tier_reference_machine():
    assert cpu_tier(FX8350) == Tier.DIAMOND


@pytest.mark.parametrize("flags", [{"npt"}, {"ept"}, {"ept", "vmx"}])
def test_cpu_with_slat(flags):
    assert cpu_tier(cpu(4, flags=frozenset(flags))) == Tier.SILVER


@pytest.mark.parametrize("flags", [set(), {"vmx"}, {"svm"}])
def test_cpu_without_slat_is_unsupported(flags):
    # e.g. a VM without nested virtualisation.
    assert cpu_tier(cpu(16, flags=frozenset(flags))) == Tier.UNSUPPORTED


@pytest.mark.parametrize(
    ("family", "model", "expected"),
    [
        (6, 36, Tier.UNSUPPORTED),  # pre-Westmere
        (6, 26, Tier.UNSUPPORTED),  # Nehalem
        (6, 46, Tier.UNSUPPORTED),  # Nehalem-EX, the listed exception
        (6, 37, Tier.SILVER),  # Westmere
        (6, 47, Tier.SILVER),
        (6, 158, Tier.SILVER),
        (25, 33, Tier.SILVER),  # Zen 3
        (None, None, Tier.SILVER),  # unknown generation passes, as officially
        (6, None, Tier.SILVER),
    ],
)
def test_cpu_generation(family, model, expected):
    assert cpu_tier(cpu(4, family=family, model=model)) == expected


# --- memory ------------------------------------------------------------------


@pytest.mark.parametrize(
    ("mb", "expected"),
    [
        (16384, Tier.DIAMOND),
        (8192, Tier.DIAMOND),
        (8191, Tier.UNSUPPORTED),  # RamAmountNotPerformant
        (6144, Tier.UNSUPPORTED),
        (4096, Tier.UNSUPPORTED),
        (2048, Tier.UNSUPPORTED),  # NotEnoughRam
        (0, Tier.UNSUPPORTED),
        (None, Tier.UNSUPPORTED),  # unknown size counts as 0
    ],
)
def test_memory_tier(mb, expected):
    assert memory_tier(mb) == expected


# --- machine -----------------------------------------------------------------


def test_machine_reference_is_diamond_on_linux():
    assert machine_tier(FX8350, 16384, hdd=False) == Tier.DIAMOND


def test_machine_reference_as_windows_sees_it_is_gold():
    # 4 cores / 8 threads, 16 GB, unknown GPU.
    assert machine_tier(cpu(4, 8), 16384, hdd=False) == Tier.GOLD


def test_machine_is_min_of_cpu_and_memory():
    assert machine_tier(cpu(4, 4), 32768, hdd=False) == Tier.SILVER
    assert machine_tier(cpu(16, 32), 4096, hdd=False) == Tier.UNSUPPORTED


def test_machine_on_hdd_is_unsupported():
    assert machine_tier(cpu(16, 32), 65536, hdd=True) == Tier.UNSUPPORTED


# --- override ----------------------------------------------------------------


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        ("silver", Tier.SILVER),
        ("GOLD", Tier.GOLD),
        (" Diamond ", Tier.DIAMOND),
        ("unsupported", Tier.UNSUPPORTED),
        ("1", Tier.UNSUPPORTED),
        ("2", Tier.SILVER),
        ("4", Tier.DIAMOND),
        # Ignored:
        ("unknown", None),
        ("0", None),
        ("5", None),
        ("200", None),  # the header/LocalState numbering is not accepted
        ("platinum", None),
        ("", None),
        (None, None),
    ],
)
def test_parse_override(value, expected):
    assert parse_override(value) == expected


def machine(cores: int, installed_mb: int | None) -> MachineInfo:
    return MachineInfo(
        cpu=cpu(cores),
        arch="x86_64",
        initial_clock_mhz=None,
        max_clock_mhz=None,
        memory_bytes=None,
        installed_memory_mb=installed_mb,
        vram_bytes=None,
    )


def test_assess_uses_override(tmp_path):
    env = {"RECESS_MACHINE_TIER": "gold"}
    assert assess(machine(2, 1024), hdd_paths=[tmp_path], env=env) == Tier.GOLD


def test_assess_ignores_bad_override(tmp_path):
    env = {"RECESS_MACHINE_TIER": "platinum"}
    assert assess(machine(2, 1024), hdd_paths=[tmp_path], env=env) == Tier.UNSUPPORTED


def test_assess_rules_without_override():
    assert assess(machine(8, 16384), hdd_paths=[], env={}) == Tier.DIAMOND


def test_assess_live_system():
    # Smoke test: whatever this machine is, it gets a real tier.
    assert assess(env={}) in (Tier.UNSUPPORTED, Tier.SILVER, Tier.GOLD, Tier.DIAMOND)


# --- mountinfo ---------------------------------------------------------------

MOUNTINFO = """\
42 1 0:35 /@ / rw,noatime shared:1 - btrfs /dev/nvme0n1p2 rw,ssd,subvol=/@
66 42 0:35 /@home /home rw,noatime shared:197 - btrfs /dev/nvme0n1p2 rw,ssd,subvol=/@home
70 42 8:17 / /home/me/My\\040Games rw - ext4 /dev/sdb1 rw
71 42 0:40 / /homework rw - tmpfs tmpfs rw
72 42 0:41 / /var/lib/waydroid/rootfs rw - erofs /dev/loop0 ro
garbage line
"""


@pytest.mark.parametrize(
    ("path", "source"),
    [
        ("/", "/dev/nvme0n1p2"),
        ("/etc/fstab", "/dev/nvme0n1p2"),
        ("/home", "/dev/nvme0n1p2"),
        ("/home/me/.local/share/recess", "/dev/nvme0n1p2"),  # longest prefix wins
        ("/home/me/My Games/x", "/dev/sdb1"),  # \040 unescaped to a space
        ("/homework/a", "tmpfs"),  # /home is not a prefix of /homework
        ("/var/lib/waydroid", "/dev/nvme0n1p2"),  # the nested mount only covers its subtree
        ("/var/lib/waydroid/rootfs/system", "/dev/loop0"),
    ],
)
def test_mount_source(path, source):
    assert mount_source(Path(path), MOUNTINFO) == source


def test_mount_source_none():
    assert mount_source(Path("/x"), "") is None


# --- rotational --------------------------------------------------------------


def fake_disk(sys_dir: Path, disk: str, dev: str, rotational: str, partitions: dict[str, str]):
    """A fake sysfs: /sys/block-like device dirs plus the /sys/dev/block/MAJ:MIN symlinks."""
    disk_dir = sys_dir / "devices" / disk
    (disk_dir / "queue").mkdir(parents=True)
    (disk_dir / "queue" / "rotational").write_text(rotational + "\n")
    links = sys_dir / "dev" / "block"
    links.mkdir(parents=True, exist_ok=True)
    (links / dev).symlink_to(disk_dir)
    for name, part_dev in partitions.items():
        part = disk_dir / name
        part.mkdir()
        (part / "partition").write_text("1\n")
        (links / part_dev).symlink_to(part)


def test_rotational_partition_reads_parent(tmp_path):
    fake_disk(tmp_path, "sda", "8:0", "1", {"sda1": "8:1"})
    assert is_rotational((8, 1), tmp_path) is True
    assert is_rotational((8, 0), tmp_path) is True


def test_rotational_ssd(tmp_path):
    fake_disk(tmp_path, "nvme0n1", "259:0", "0", {"nvme0n1p2": "259:2"})
    assert is_rotational((259, 2), tmp_path) is False


def test_rotational_device_mapper_uses_own_flag(tmp_path):
    # dm-0 (LUKS on an HDD) carries rotational=1 itself; no partition file.
    fake_disk(tmp_path, "dm-0", "254:0", "1", {})
    assert is_rotational((254, 0), tmp_path) is True


def test_rotational_unknown_device(tmp_path):
    assert is_rotational((8, 99), tmp_path) is None


# --- block device + on_hdd ---------------------------------------------------


def real_mountinfo() -> str:
    return Path("/proc/self/mountinfo").read_text()


def test_block_device_missing_path_uses_nearest_parent(tmp_path):
    mi = real_mountinfo()
    assert block_device(tmp_path / "not" / "yet", mi) == block_device(tmp_path, mi)


def test_block_device_anonymous_dev_without_dev_source(tmp_path):
    # An anonymous-device mount whose source isn't a /dev node (tmpfs) can't be told.
    if os.major(os.stat(tmp_path).st_dev) != 0:
        pytest.skip("tmp_path is on a real block device here")
    mi = f"1 0 0:99 / {tmp_path} rw - tmpfs tmpfs rw\n"
    assert block_device(tmp_path, mi) is None


@pytest.mark.parametrize(("rotational", "expected"), [("1", True), ("0", False)])
def test_on_hdd_with_fake_sysfs(tmp_path, rotational, expected):
    # The real device of / (tmp_path is often tmpfs), judged through a fake sysfs.
    dev = block_device(Path("/"), real_mountinfo())
    if dev is None:
        pytest.skip("can't resolve / to a block device here")
    sys_dir = tmp_path / "sys"
    fake_disk(sys_dir, "disk", f"{dev[0]}:{dev[1]}", rotational, {})
    assert on_hdd([Path("/etc")], sys_dir) is expected


def test_on_hdd_unknown_counts_as_not_hdd(tmp_path):
    assert on_hdd([tmp_path], tmp_path / "empty-sys") is False


def test_on_hdd_no_paths():
    assert on_hdd([]) is False
