"""Host facts for PerformanceCharacteristics, and the host half of the Houdini rule."""

from pathlib import Path

import pytest

from recess.core.machine import (
    has_houdini,
    installed_memory_from_memtotal,
    is_arm64,
    parse_cpuinfo,
    parse_meminfo,
    read_cpufreq,
    read_installed_memory_mb,
    read_machine,
    read_vram,
)


def cpuinfo(*cpus: dict[str, str]) -> str:
    """Build /proc/cpuinfo text: one block per CPU, blank line between blocks."""
    blocks = []
    for n, fields in enumerate(cpus):
        lines = [f"processor\t: {n}"] + [f"{k}\t: {v}" for k, v in fields.items()]
        blocks.append("\n".join(lines))
    return "\n\n".join(blocks) + "\n\n"


def x86(vendor: str, physical_id: int, core_id: int) -> dict[str, str]:
    return {
        "vendor_id": vendor,
        "model name": "Some CPU",
        "cpu MHz": "4141.995",
        "physical id": str(physical_id),
        "core id": str(core_id),
        "flags": "fpu vme de: not a real key",  # a colon inside a value
    }


# --- /proc/cpuinfo -----------------------------------------------------------


def test_cpuinfo_no_smt():
    # FX-8350: 8 cores, one thread each, physical id 1 (as on the reference machine).
    info = parse_cpuinfo(cpuinfo(*(x86("AuthenticAMD", 1, c) for c in range(8))))
    assert (info.vendor, info.physical_cores, info.logical_cores) == ("AuthenticAMD", 8, 8)


def test_cpuinfo_smt_counts_threads_once():
    # 4 cores x 2 threads: siblings share a core id.
    cpus = [x86("GenuineIntel", 0, c) for c in range(4)] * 2
    info = parse_cpuinfo(cpuinfo(*cpus))
    assert (info.physical_cores, info.logical_cores) == (4, 8)


def test_cpuinfo_dual_socket_core_ids_repeat():
    # Each socket numbers its cores from 0: (physical id, core id) pairs keep them apart.
    cpus = [x86("GenuineIntel", s, c) for s in (0, 1) for c in range(4)]
    info = parse_cpuinfo(cpuinfo(*cpus))
    assert (info.physical_cores, info.logical_cores) == (8, 8)


def test_cpuinfo_without_topology_falls_back_to_logical():
    cpus = [{"vendor_id": "GenuineIntel"} for _ in range(4)]
    info = parse_cpuinfo(cpuinfo(*cpus))
    assert (info.physical_cores, info.logical_cores) == (4, 4)


def test_cpuinfo_partial_topology_falls_back_to_logical():
    cpus = [x86("GenuineIntel", 0, 0), {"vendor_id": "GenuineIntel"}]
    info = parse_cpuinfo(cpuinfo(*cpus))
    assert info.physical_cores == 2


def test_cpuinfo_arm_has_no_vendor():
    text = cpuinfo({"CPU implementer": "0x41"}, {"CPU implementer": "0x41"})
    # ARM kernels append a trailer block without "processor": it must not count.
    text += "Hardware\t: Some SoC\nSerial\t: 0000\n"
    info = parse_cpuinfo(text)
    assert (info.vendor, info.logical_cores) == ("", 2)


def test_cpuinfo_family_model_flags():
    fields = x86("GenuineIntel", 0, 0) | {
        "cpu family": "6",
        "model": "158",
        "flags": "fpu vmx sse4_2",
        "vmx flags": "vnmi preemption_timer ept vpid",
    }
    info = parse_cpuinfo(cpuinfo(fields))
    assert (info.family, info.model) == (6, 158)
    # "vmx flags" is merged in: newer kernels list EPT there.
    assert {"vmx", "sse4_2", "ept", "vpid"} <= info.flags


def test_cpuinfo_model_name_is_not_model():
    info = parse_cpuinfo(cpuinfo(x86("AuthenticAMD", 0, 0) | {"model": "2"}))
    assert info.model == 2


def test_cpuinfo_without_family_model():
    info = parse_cpuinfo(cpuinfo({"CPU implementer": "0x41"}))
    assert (info.family, info.model, info.flags) == (None, None, frozenset())


def test_cpuinfo_empty():
    info = parse_cpuinfo("")
    assert (info.vendor, info.physical_cores, info.logical_cores) == ("", 0, 0)


# --- /proc/meminfo -----------------------------------------------------------


def test_meminfo_total_in_bytes():
    text = "MemTotal:       16311004 kB\nMemFree:          669088 kB\n"
    assert parse_meminfo(text) == 16311004 * 1024


def test_meminfo_ignores_other_totals():
    text = "SwapTotal:       1000 kB\nMemTotal:       2000 kB\n"
    assert parse_meminfo(text) == 2000 * 1024


def test_meminfo_missing():
    assert parse_meminfo("MemFree: 1 kB\n") is None


# --- installed memory --------------------------------------------------------


def memory_blocks(root: Path, block_size_hex: str, states: list[str | None]) -> Path:
    """A fake /sys/devices/system/memory: one memoryN dir per state ("1", "0", or None = no file)."""
    write(root / "block_size_bytes", block_size_hex + "\n")
    write(root / "auto_online_blocks", "online\n")  # a non-block entry that must be ignored
    for n, state in enumerate(states):
        (root / f"memory{n}").mkdir(parents=True)
        if state is not None:
            write(root / f"memory{n}/online", state + "\n")
    return root


def test_installed_memory_counts_online_blocks(tmp_path):
    # The reference machine: 128 blocks of 128 MiB (0x8000000) = 16 GiB.
    root = memory_blocks(tmp_path, "8000000", ["1"] * 128)
    assert read_installed_memory_mb(root) == 16384


def test_installed_memory_skips_offline_blocks(tmp_path):
    root = memory_blocks(tmp_path, "8000000", ["1"] * 64 + ["0"] * 64)
    assert read_installed_memory_mb(root) == 8192


def test_installed_memory_block_without_online_file_counts(tmp_path):
    root = memory_blocks(tmp_path, "8000000", [None, "1"])
    assert read_installed_memory_mb(root) == 256


def test_installed_memory_missing_or_garbage(tmp_path):
    assert read_installed_memory_mb(tmp_path / "nope") is None
    write(tmp_path / "block_size_bytes", "zz\n")
    assert read_installed_memory_mb(tmp_path) is None


def test_installed_memory_no_blocks(tmp_path):
    write(tmp_path / "block_size_bytes", "8000000\n")
    assert read_installed_memory_mb(tmp_path) is None


@pytest.mark.parametrize(
    ("memtotal_kib", "expected_mb"),
    [
        (16311004, 16384),  # the reference machine's MemTotal
        (7_990_000, 8192),  # a typical 8 GB machine: MemTotal alone would miss the 8192 MB line
        (8 * 1024 * 1024, 8192),  # exactly 8 GiB stays 8 GiB
    ],
)
def test_installed_memory_from_memtotal(memtotal_kib, expected_mb):
    assert installed_memory_from_memtotal(memtotal_kib * 1024) == expected_mb


# --- cpufreq -----------------------------------------------------------------


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)


def test_cpufreq_prefers_base_frequency(tmp_path):
    write(tmp_path / "base_frequency", "3600000\n")
    write(tmp_path / "cpuinfo_max_freq", "5000000\n")
    assert read_cpufreq(tmp_path) == (3600, 5000)


def test_cpufreq_without_base_uses_max(tmp_path):
    # acpi-cpufreq (the FX-8350 reference machine) has no base_frequency.
    write(tmp_path / "cpuinfo_max_freq", "4000000\n")
    assert read_cpufreq(tmp_path) == (4000, 4000)


def test_cpufreq_missing_dir(tmp_path):
    assert read_cpufreq(tmp_path / "nope") == (None, None)


def test_cpufreq_garbage(tmp_path):
    write(tmp_path / "cpuinfo_max_freq", "<unknown>\n")
    assert read_cpufreq(tmp_path) == (None, None)


# --- VRAM --------------------------------------------------------------------


def test_vram_largest_card(tmp_path):
    write(tmp_path / "card0/device/mem_info_vram_total", "536870912\n")  # iGPU carve-out
    write(tmp_path / "card1/device/mem_info_vram_total", "10720641024\n")
    assert read_vram(tmp_path) == 10720641024


def test_vram_skips_connectors_and_cards_without_it(tmp_path):
    write(tmp_path / "card1-DP-1/device/mem_info_vram_total", "999\n")
    (tmp_path / "card2/device").mkdir(parents=True)  # e.g. i915/nvidia: no such file
    assert read_vram(tmp_path) is None


def test_vram_missing_dir(tmp_path):
    assert read_vram(tmp_path / "nope") is None


# --- architecture ------------------------------------------------------------


@pytest.mark.parametrize(
    ("arch", "expected"),
    [
        ("aarch64", True),
        ("arm64", True),
        ("ARM64", True),
        ("x86_64", False),
        ("AMD64", False),
        ("armv7l", False),  # 32-bit ARM: can't run arm64-v8a games
        ("", False),
    ],
)
def test_is_arm64(arch, expected):
    assert is_arm64(arch) is expected


# --- whole tree --------------------------------------------------------------


def test_read_machine_full_tree(tmp_path):
    write(tmp_path / "proc/cpuinfo", cpuinfo(*(x86("AuthenticAMD", 1, c) for c in range(8))))
    write(tmp_path / "proc/meminfo", "MemTotal:       16311004 kB\n")
    write(tmp_path / "sys/devices/system/cpu/cpu0/cpufreq/cpuinfo_max_freq", "4000000\n")
    write(tmp_path / "sys/class/drm/card1/device/mem_info_vram_total", "10720641024\n")
    memory_blocks(tmp_path / "sys/devices/system/memory", "8000000", ["1"] * 128)

    m = read_machine(tmp_path, arch="x86_64")

    assert m.arch == "x86_64"
    assert m.cpu.physical_cores == 8
    assert (m.initial_clock_mhz, m.max_clock_mhz) == (4000, 4000)
    assert m.memory_bytes == 16702468096
    assert m.installed_memory_mb == 16384
    assert m.vram_bytes == 10720641024


def test_read_machine_minimal_container(tmp_path):
    # Only /proc/cpuinfo: everything optional is None, nothing raises.
    write(tmp_path / "proc/cpuinfo", cpuinfo({"vendor_id": "GenuineIntel"}))

    m = read_machine(tmp_path)

    assert m.cpu.logical_cores == 1
    assert (m.initial_clock_mhz, m.max_clock_mhz, m.memory_bytes, m.vram_bytes) == (
        None,
        None,
        None,
        None,
    )
    assert m.installed_memory_mb is None


def test_read_machine_installed_memory_falls_back_to_memtotal(tmp_path):
    write(tmp_path / "proc/cpuinfo", cpuinfo({"vendor_id": "GenuineIntel"}))
    write(tmp_path / "proc/meminfo", "MemTotal:        7990000 kB\n")

    assert read_machine(tmp_path).installed_memory_mb == 8192


def test_read_machine_live_system():
    # Smoke test against the real /proc and /sys.
    m = read_machine()
    assert m.arch != ""
    assert m.cpu.logical_cores >= 1
    assert 1 <= m.cpu.physical_cores <= m.cpu.logical_cores


@pytest.mark.parametrize(
    ("arch", "arm_translation", "expected"),
    [
        ("x86_64", True, True),  # libhoudini or libndk_translation in Android
        ("x86_64", False, False),
        ("x86_64", None, False),  # not known yet
        ("aarch64", False, True),  # runs ARM natively
        ("aarch64", None, True),
    ],
)
def test_has_houdini(arch, arm_translation, expected):
    assert has_houdini(arch, arm_translation) is expected
