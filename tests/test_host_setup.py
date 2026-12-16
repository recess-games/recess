"""Host setup: files under a temporary root, commands recorded instead of run. Never needs root."""

import fnmatch
import functools
import json
import re
import subprocess
import sys
from pathlib import Path

import pytest

import recess.__main__ as cli
from recess.android import container, google_files, host_setup, overlay

DATA_DIR = Path(host_setup.__file__).parent
DESTINATIONS = {
    "pcs-redirect.nft": "etc/recess/pcs-redirect.nft",
    "recess-pcs-redirect.service": "etc/systemd/system/recess-pcs-redirect.service",
    "99-waydroid-udisks-ignore.rules": "etc/udev/rules.d/99-waydroid-udisks-ignore.rules",
}


class FakeSystem:
    """Records every command. ufw reports `ufw_status` and keeps a rule set like the real one
    (`ufw_rules`: rules the user already had); a command in `fail` exits 1."""

    def __init__(self, *, ufw_installed=True, ufw_status="Status: active\n", fail=()):
        self.calls: list[tuple[tuple[str, ...], bool]] = []
        self.ufw_installed = ufw_installed
        self.ufw_status = ufw_status
        self.ufw_rules: set[tuple[str, ...]] = set()
        self.fail = set(fail)

    def _ufw(self, args):
        if args == ("status",):
            return self.ufw_status
        if args[:2] == ("--force", "delete"):
            self.ufw_rules.discard(args[2:])
            return "Rule deleted\nRule deleted (v6)\n"
        if args in self.ufw_rules:
            return "Skipping adding existing rule\nSkipping adding existing rule (v6)\n"
        self.ufw_rules.add(args)
        word = "Rules updated" if args[0] == "route" else "Rule added"
        return f"{word}\n{word} (v6)\n"

    def run(self, *cmd, check=True):
        self.calls.append((cmd, check))
        code = 1 if cmd[:2] in self.fail else 0
        out = self._ufw(cmd[1:]) if cmd[0] == "ufw" and not code else ""
        if check and code:
            raise subprocess.CalledProcessError(code, list(cmd), out, "boom")
        return subprocess.CompletedProcess(list(cmd), code, out, "")

    def which(self, name):
        return f"/usr/bin/{name}" if name == "ufw" and self.ufw_installed else None

    @property
    def commands(self):
        return [cmd for cmd, _ in self.calls]


@pytest.fixture
def system(monkeypatch):
    fake = FakeSystem()
    monkeypatch.setattr(host_setup, "_run", fake.run)
    monkeypatch.setattr(host_setup.shutil, "which", fake.which)
    monkeypatch.setattr(host_setup.os, "geteuid", lambda: 0)
    return fake


def ufw_commands(fake):
    return [cmd for cmd in fake.commands if cmd[0] == "ufw" and cmd != ("ufw", "status")]


# --- data files --------------------------------------------------------------------------


def test_every_listed_file_ships_with_the_package():
    for name, _ in host_setup.FILES:
        assert (DATA_DIR / name).is_file(), name


def test_unit_loads_the_installed_nft_file_and_drops_the_table_on_stop():
    unit = (DATA_DIR / host_setup.UNIT).read_text()
    assert "ExecStart=nft -f /etc/recess/pcs-redirect.nft" in unit
    assert "ExecStop=nft delete table ip recess_pcs" in unit
    assert "Before=waydroid-container.service" in unit
    assert "RemainAfterExit=yes" in unit
    assert "WantedBy=multi-user.target" in unit


def test_nft_file_redirects_both_pcs_ports_and_can_be_loaded_twice():
    nft = (DATA_DIR / "pcs-redirect.nft").read_text()
    lines = [line.strip() for line in nft.splitlines() if line.strip()]
    rules = [line for line in lines if not line.startswith("#")]
    # Create (no-op if present), delete, then define: loading again replaces the table.
    assert rules[:3] == [
        "table ip recess_pcs",
        "delete table ip recess_pcs",
        "table ip recess_pcs {",
    ]
    assert 'iifname "waydroid0" ip daddr 10.0.2.2 tcp dport { 50050, 50051 } redirect' in nft


def udev_backing_file_patterns() -> list[str]:
    rule = (DATA_DIR / "99-waydroid-udisks-ignore.rules").read_text()
    m = re.search(r'ATTR\{loop/backing_file\}=="([^"]+)"', rule)
    assert m, "no backing_file match in the rule"
    return m.group(1).split("|")


def test_udev_rule_sets_udisks_ignore():
    rule = (DATA_DIR / "99-waydroid-udisks-ignore.rules").read_text()
    assert 'ENV{UDISKS_IGNORE}="1"' in rule


# Backing files of Waydroid's loop devices as losetup shows them: the image itself and
# APEXes, on Android 16 and Android 17 (which mounts product and system_ext under /system).
@pytest.mark.parametrize(
    "backing_file",
    [
        "/var/lib/waydroid/images/vendor.img",
        "/etc/waydroid-extra/images/system.img",
        "/system/apex/com.android.adbd.apex",
        "/vendor/apex/com.android.hardware.audio.apex",
        "/product/apex/com.google.android.gmssystem.apex",
        "/system_ext/apex/com.android.vndk.v34.apex",
        "/system/product/apex/com.google.android.gmssystem.prodvic.apex",
        "/system/system_ext/apex/com.android.vndk.v34.apex",
    ],
)
def test_udev_rule_ignores_waydroids_loop_devices(backing_file):
    # udev matches with fnmatch, without FNM_PATHNAME: `*` also matches `/`.
    assert any(fnmatch.fnmatchcase(backing_file, p) for p in udev_backing_file_patterns())


def test_udev_rule_leaves_other_loop_devices_alone():
    for other in ("/home/me/disk.img", "/var/lib/snapd/snaps/core_1.snap"):
        assert not any(fnmatch.fnmatchcase(other, p) for p in udev_backing_file_patterns())


def test_ufw_rules_cover_dhcp_dns_routing_and_pcs():
    assert set(host_setup.UFW_RULES) == {
        ("allow", "in", "on", "waydroid0", "to", "any", "port", "67", "proto", "udp"),
        ("allow", "in", "on", "waydroid0", "to", "any", "port", "53"),
        ("route", "allow", "in", "on", "waydroid0"),
        ("route", "allow", "out", "on", "waydroid0"),
        ("allow", "in", "on", "waydroid0", "to", "any", "port", "50050:50051", "proto", "tcp"),
    }


# --- install -----------------------------------------------------------------------------


def test_install_writes_each_file_byte_for_byte_with_mode_0644(system, tmp_path):
    host_setup.install(tmp_path)
    for name, rel in DESTINATIONS.items():
        dest = tmp_path / rel
        assert dest.read_bytes() == (DATA_DIR / name).read_bytes(), name
        assert dest.stat().st_mode & 0o777 == 0o644, name


def test_install_runs_udev_then_systemd_then_ufw_then_checks_the_table(system, tmp_path):
    host_setup.install(tmp_path)
    expected = [
        ("udevadm", "control", "--reload-rules"),
        (
            "udevadm",
            "trigger",
            "--subsystem-match=block",
            "--sysname-match=loop*",
            "--action=change",
        ),
        ("systemctl", "daemon-reload"),
        ("systemctl", "enable", host_setup.UNIT),
        ("systemctl", "restart", host_setup.UNIT),
        ("ufw", "status"),
        *(("ufw", *rule) for rule in host_setup.UFW_RULES),
        ("nft", "list", "table", "ip", "recess_pcs"),
    ]
    assert system.commands == expected


def test_install_checks_every_command_except_the_ufw_status_probe(system, tmp_path):
    host_setup.install(tmp_path)
    unchecked = [cmd for cmd, check in system.calls if not check]
    assert unchecked == [("ufw", "status")]


def test_files_are_written_before_any_command_runs(system, tmp_path, monkeypatch):
    seen = []

    def run(*cmd, check=True):
        seen.append(all((tmp_path / rel).exists() for rel in DESTINATIONS.values()))
        return system.run(*cmd, check=check)

    monkeypatch.setattr(host_setup, "_run", run)
    host_setup.install(tmp_path)
    assert seen and all(seen)


def test_install_skips_ufw_when_inactive(system, tmp_path):
    system.ufw_status = "Status: inactive\n"
    host_setup.install(tmp_path)
    assert ufw_commands(system) == []


def test_install_skips_ufw_when_not_installed(system, tmp_path):
    system.ufw_installed = False
    host_setup.install(tmp_path)
    assert all(cmd[0] != "ufw" for cmd in system.commands)


def test_install_twice_gives_the_same_files_and_commands(system, tmp_path):
    host_setup.install(tmp_path)
    first = list(system.commands)
    system.calls.clear()
    host_setup.install(tmp_path)
    assert system.commands == first
    for name, rel in DESTINATIONS.items():
        assert (tmp_path / rel).read_bytes() == (DATA_DIR / name).read_bytes()


def test_install_overwrites_an_outdated_file(system, tmp_path):
    old = tmp_path / DESTINATIONS["pcs-redirect.nft"]
    old.parent.mkdir(parents=True)
    old.write_text("old rule")
    old.chmod(0o600)
    host_setup.install(tmp_path)
    assert old.read_bytes() == (DATA_DIR / "pcs-redirect.nft").read_bytes()
    assert old.stat().st_mode & 0o777 == 0o644


def test_install_fails_when_the_table_is_missing_afterwards(system, tmp_path):
    system.fail = {("nft", "list")}
    with pytest.raises(subprocess.CalledProcessError):
        host_setup.install(tmp_path)


def test_install_stops_at_the_first_failing_command(system, tmp_path):
    system.fail = {("systemctl", "enable")}
    with pytest.raises(subprocess.CalledProcessError):
        host_setup.install(tmp_path)
    assert system.commands[-1] == ("systemctl", "enable", host_setup.UNIT)


def test_install_copies_the_overlay_first(system, tmp_path, monkeypatch):
    calls = []
    monkeypatch.setattr(
        overlay, "install", lambda staged, root: calls.append((staged, root, list(system.calls)))
    )
    host_setup.install(tmp_path, overlay_from=tmp_path / "staged")
    assert calls == [(tmp_path / "staged", tmp_path, [])]  # before any command


def test_install_stops_when_the_overlay_cant_be_installed(system, tmp_path, monkeypatch):
    def refuse(staged, root):
        raise overlay.OverlayError("not ours")

    monkeypatch.setattr(overlay, "install", refuse)
    with pytest.raises(overlay.OverlayError):
        host_setup.install(tmp_path, overlay_from=tmp_path / "staged")
    assert system.calls == []
    assert not (tmp_path / "etc").exists()


def test_install_without_overlay_leaves_it_alone(system, tmp_path, monkeypatch):
    monkeypatch.setattr(overlay, "install", lambda *a: pytest.fail("no overlay"))
    host_setup.install(tmp_path)


def test_remove_removes_the_overlay_files(system, tmp_path, monkeypatch):
    calls = []
    monkeypatch.setattr(overlay, "remove", lambda root: calls.append(root))
    host_setup.remove(tmp_path)
    assert calls == [tmp_path]


def test_install_and_remove_change_the_container_config(system, tmp_path):
    config = tmp_path / container.CONFIG
    config.parent.mkdir(parents=True)
    config.write_text("lxc.no_new_privs = 1\n")
    host_setup.install(tmp_path)
    assert "lxc.no_new_privs = 0\n" in config.read_text()
    host_setup.remove(tmp_path)
    assert config.read_text() == "lxc.no_new_privs = 1\n"


def test_install_without_root_touches_nothing(system, tmp_path, monkeypatch):
    monkeypatch.setattr(host_setup.os, "geteuid", lambda: 1000)
    with pytest.raises(PermissionError, match="root"):
        host_setup.install(tmp_path)
    assert list(tmp_path.iterdir()) == []
    assert system.calls == []


# --- remove ------------------------------------------------------------------------------


def test_remove_stops_the_unit_before_deleting_its_file(system, tmp_path, monkeypatch):
    host_setup.install(tmp_path)
    system.calls.clear()
    unit = tmp_path / DESTINATIONS[host_setup.UNIT]
    present_at_stop = []

    def run(*cmd, check=True):
        if cmd[:2] == ("systemctl", "disable"):
            present_at_stop.append(unit.exists())
        return system.run(*cmd, check=check)

    monkeypatch.setattr(host_setup, "_run", run)
    host_setup.remove(tmp_path)
    assert present_at_stop == [True]


def test_remove_deletes_the_files_and_the_empty_recess_folder(system, tmp_path):
    host_setup.install(tmp_path)
    host_setup.remove(tmp_path)
    for rel in DESTINATIONS.values():
        assert not (tmp_path / rel).exists(), rel
    assert not (tmp_path / "etc/recess").exists()
    # Shared system folders stay.
    assert (tmp_path / "etc/systemd/system").is_dir()
    assert (tmp_path / "etc/udev/rules.d").is_dir()


def test_remove_keeps_a_recess_folder_holding_other_files(system, tmp_path):
    host_setup.install(tmp_path)
    other = tmp_path / "etc/recess/notes.txt"
    other.write_text("not ours")
    host_setup.remove(tmp_path)
    assert other.read_text() == "not ours"


def test_remove_runs_systemd_then_ufw_then_reloads(system, tmp_path):
    host_setup.install(tmp_path)
    system.calls.clear()
    host_setup.remove(tmp_path)
    assert system.commands == [
        ("systemctl", "disable", "--now", host_setup.UNIT),
        *(("ufw", "--force", "delete", *rule) for rule in host_setup.UFW_RULES),
        ("systemctl", "daemon-reload"),
        ("udevadm", "control", "--reload-rules"),
    ]


def test_remove_tolerates_a_missing_unit_and_missing_ufw_rules(system, tmp_path):
    host_setup.install(tmp_path)
    system.fail = {("systemctl", "disable"), ("ufw", "--force")}
    host_setup.remove(tmp_path)  # unit and rules already gone: no error
    unchecked = {cmd[:2] for cmd, check in system.calls if not check}
    assert unchecked == {("systemctl", "disable"), ("ufw", "status"), ("ufw", "--force")}


def test_remove_with_nothing_installed_touches_no_ufw_rule(system, tmp_path):
    host_setup.remove(tmp_path)
    assert ufw_commands(system) == []


# --- ufw: only what setup added ----------------------------------------------------------

RECORD = "etc/recess/ufw-rules.json"


def recorded(tmp_path):
    return [tuple(r) for r in json.loads((tmp_path / RECORD).read_text())]


def test_install_records_the_rules_it_added(system, tmp_path):
    host_setup.install(tmp_path)
    assert recorded(tmp_path) == list(host_setup.UFW_RULES)
    assert (tmp_path / RECORD).stat().st_mode & 0o777 == 0o644


def test_install_does_not_record_rules_the_user_already_had(system, tmp_path):
    dhcp, dns, *ours = host_setup.UFW_RULES
    system.ufw_rules = {dhcp, dns}
    host_setup.install(tmp_path)
    assert recorded(tmp_path) == ours


def test_remove_keeps_rules_the_user_had_before(system, tmp_path):
    """The bug this record fixes: removing setup deleted DHCP and cut the container's network."""
    before = set(host_setup.UFW_RULES[:4])
    system.ufw_rules = set(before)
    host_setup.install(tmp_path)
    host_setup.remove(tmp_path)
    assert system.ufw_rules == before


def test_a_second_install_keeps_the_rules_the_first_one_added(system, tmp_path):
    host_setup.install(tmp_path)  # adds all five
    host_setup.install(tmp_path)  # ufw now skips all five as existing
    assert recorded(tmp_path) == list(host_setup.UFW_RULES)
    host_setup.remove(tmp_path)
    assert system.ufw_rules == set()


def test_install_records_each_rule_as_soon_as_it_is_added(system, tmp_path):
    system.fail = {("ufw", "route")}
    with pytest.raises(subprocess.CalledProcessError):
        host_setup.install(tmp_path)
    assert recorded(tmp_path) == list(host_setup.UFW_RULES[:2])


def test_install_with_ufw_inactive_records_nothing(system, tmp_path):
    system.ufw_status = "Status: inactive\n"
    host_setup.install(tmp_path)
    assert not (tmp_path / RECORD).exists()


def test_remove_deletes_recorded_rules_even_with_ufw_inactive_now(system, tmp_path):
    host_setup.install(tmp_path)
    system.ufw_status = "Status: inactive\n"
    host_setup.remove(tmp_path)
    assert system.ufw_rules == set()


def test_remove_deletes_the_record(system, tmp_path):
    host_setup.install(tmp_path)
    host_setup.remove(tmp_path)
    assert not (tmp_path / RECORD).exists()
    assert not (tmp_path / "etc/recess").exists()


@pytest.mark.parametrize(
    ("output", "added"),
    [
        ("Rule added\nRule added (v6)\n", True),
        ("Rules updated\nRules updated (v6)\n", True),
        ("Skipping adding existing rule\nSkipping adding existing rule (v6)\n", False),
        ("Skipping adding existing rule\nRule added (v6)\n", True),  # v6 half was missing
        ("", False),
    ],
)
def test_rule_added_reads_ufw_output(output, added):
    assert host_setup._rule_added(output) is added


def test_remove_without_root_touches_nothing(system, tmp_path, monkeypatch):
    host_setup.install(tmp_path)
    system.calls.clear()
    monkeypatch.setattr(host_setup.os, "geteuid", lambda: 1000)
    with pytest.raises(PermissionError):
        host_setup.remove(tmp_path)
    assert all((tmp_path / rel).exists() for rel in DESTINATIONS.values())
    assert system.calls == []


# --- helpers -----------------------------------------------------------------------------


def test_run_passes_an_argument_list_without_a_shell(monkeypatch):
    seen = {}

    def fake_run(cmd, **kwargs):
        seen["cmd"], seen["kwargs"] = cmd, kwargs
        return subprocess.CompletedProcess(cmd, 0, "", "")

    monkeypatch.setattr(host_setup.subprocess, "run", fake_run)
    host_setup._run("udevadm", "trigger", "--sysname-match=loop*", check=False)
    assert list(seen["cmd"]) == ["udevadm", "trigger", "--sysname-match=loop*"]
    assert seen["kwargs"] == {"check": False, "capture_output": True, "text": True}


def test_run_logs_the_command(monkeypatch, caplog):
    monkeypatch.setattr(
        host_setup.subprocess, "run", lambda cmd, **kw: subprocess.CompletedProcess(cmd, 0, "", "")
    )
    with caplog.at_level("INFO", logger=host_setup.__name__):
        host_setup._run("systemctl", "daemon-reload")
    assert "systemctl daemon-reload" in caplog.text


def test_run_really_runs_and_raises_on_failure():
    ok = host_setup._run(sys.executable, "-c", "print('hi')")
    assert ok.stdout == "hi\n"
    with pytest.raises(subprocess.CalledProcessError) as err:
        host_setup._run(sys.executable, "-c", "import sys; sys.stderr.write('bad'); sys.exit(3)")
    assert err.value.returncode == 3
    assert err.value.stderr == "bad"


# --- running as root: pkexec ------------------------------------------------------------


class FakePkexec:
    """Stands in for subprocess.run of the pkexec command: records it, exits with `code`."""

    def __init__(self, code=0):
        self.code = code
        self.cmds = []

    def __call__(self, cmd, check=False):
        self.cmds.append(cmd)
        return subprocess.CompletedProcess(cmd, self.code)


@pytest.fixture
def user(monkeypatch):
    """Not root, pkexec installed, and its run replaced."""
    fake = FakePkexec()
    monkeypatch.setattr(host_setup.os, "geteuid", lambda: 1000)
    monkeypatch.setattr(
        host_setup.shutil, "which", lambda name: "/usr/bin/pkexec" if name == "pkexec" else None
    )
    monkeypatch.setattr(host_setup.subprocess, "run", fake)
    return fake


@pytest.mark.parametrize("action", ["install", "remove"])
def test_run_as_root_starts_this_module_once_through_pkexec(user, action):
    assert host_setup.run_as_root(action) == 0
    assert user.cmds == [
        ["/usr/bin/pkexec", sys.executable, "-I", "-m", "recess.android.host_setup", action]
    ]


def test_run_as_root_passes_verbosity_on(user):
    host_setup.run_as_root("install", verbose=2)
    assert user.cmds[0][-3:] == ["install", "-v", "-v"]


def test_run_as_root_passes_the_staged_folder_as_an_absolute_path(user, tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    (tmp_path / "staged").mkdir()
    host_setup.run_as_root("install", overlay_from=Path("staged"))
    assert user.cmds[0][-3:] == ["install", "--overlay", str(tmp_path / "staged")]


def test_run_as_root_gives_overlay_files_only_to_install(user, tmp_path):
    with pytest.raises(ValueError):
        host_setup.run_as_root("remove", overlay_from=tmp_path)
    assert user.cmds == []


def test_run_as_root_passes_the_staged_folder_when_already_root(monkeypatch, tmp_path):
    called = []
    monkeypatch.setattr(host_setup.os, "geteuid", lambda: 0)
    monkeypatch.setitem(host_setup.ACTIONS, "install", lambda **k: called.append(k))
    assert host_setup.run_as_root("install", overlay_from=tmp_path) == 0
    assert called == [{"overlay_from": tmp_path}]


def test_run_as_root_calls_directly_when_already_root(monkeypatch):
    called = []
    monkeypatch.setattr(host_setup.os, "geteuid", lambda: 0)
    monkeypatch.setitem(host_setup.ACTIONS, "install", lambda: called.append("install"))
    monkeypatch.setattr(host_setup.subprocess, "run", lambda *a, **k: pytest.fail("no pkexec"))
    assert host_setup.run_as_root("install") == 0
    assert called == ["install"]


def test_run_as_root_without_pkexec_says_to_use_sudo(user, monkeypatch):
    monkeypatch.setattr(host_setup.shutil, "which", lambda name: None)
    with pytest.raises(PermissionError, match="sudo"):
        host_setup.run_as_root("install")
    assert user.cmds == []


@pytest.mark.parametrize(
    ("code", "message"), [(126, "cancelled or failed"), (127, "not authorized")]
)
def test_run_as_root_explains_pkexec_refusals(user, code, message):
    user.code = code
    with pytest.raises(PermissionError, match=message):
        host_setup.run_as_root("install")


def test_run_as_root_returns_the_root_process_exit_code(user):
    user.code = 1  # the root process printed its own error
    assert host_setup.run_as_root("install") == 1


def test_run_as_root_rejects_unknown_actions(user):
    with pytest.raises(ValueError):
        host_setup.run_as_root("rm -rf")
    assert user.cmds == []


def test_module_runs_as_a_script_for_pkexec():
    """`python -I -m recess.android.host_setup` must import and parse its arguments."""
    out = subprocess.run(
        [sys.executable, "-I", "-m", "recess.android.host_setup", "bogus"],
        capture_output=True,
        text=True,
        check=False,
    )
    assert out.returncode == 2
    assert "usage:" in out.stderr


# --- main: the root process --------------------------------------------------------------


@pytest.mark.parametrize("action", ["install", "remove"])
def test_main_runs_the_action(monkeypatch, action):
    called = []
    monkeypatch.setitem(host_setup.ACTIONS, action, lambda: called.append(action))
    assert host_setup.main([action]) == 0
    assert called == [action]


def test_main_passes_the_overlay_folder_to_install(monkeypatch):
    called = []
    monkeypatch.setitem(host_setup.ACTIONS, "install", lambda **k: called.append(k))
    assert host_setup.main(["install", "-v", "--overlay", "/tmp/x"]) == 0
    assert called == [{"overlay_from": Path("/tmp/x")}]


def test_main_reports_an_overlay_error(monkeypatch, capsys):
    def install(**k):
        raise overlay.OverlayError("these files aren't ours")

    monkeypatch.setitem(host_setup.ACTIONS, "install", install)
    assert host_setup.main(["install", "--overlay", "/tmp/x"]) == 1
    assert capsys.readouterr().err == "error: these files aren't ours\n"


@pytest.mark.parametrize(
    "argv",
    [
        [],
        ["bogus"],
        ["install", "--root=/tmp"],
        ["install", "x"],
        ["install", "--overlay"],
        ["remove", "--overlay", "/tmp/x"],
    ],
)
def test_main_rejects_anything_else(capsys, argv):
    assert host_setup.main(argv) == 2
    assert "usage:" in capsys.readouterr().err


def test_main_reports_a_failed_command_with_its_message(system, monkeypatch, capsys, tmp_path):
    system.fail = {("systemctl", "enable")}
    install = functools.partial(host_setup.install, tmp_path)
    monkeypatch.setitem(host_setup.ACTIONS, "install", install)
    assert host_setup.main(["install"]) == 1
    err = capsys.readouterr().err
    assert f"`systemctl enable {host_setup.UNIT}` failed: boom" in err
    assert "Traceback" not in err


def test_main_reports_missing_root(monkeypatch, capsys):
    monkeypatch.setattr(host_setup.os, "geteuid", lambda: 1000)
    assert host_setup.main(["install"]) == 1
    assert capsys.readouterr().err == "error: this needs root\n"


# --- CLI ---------------------------------------------------------------------------------


@pytest.fixture
def setup_steps(monkeypatch, tmp_path):
    """`android setup`'s steps before the root one, recorded instead of run."""
    steps = []
    monkeypatch.setenv("XDG_CACHE_HOME", str(tmp_path / "cache"))
    monkeypatch.setattr(overlay, "check_waydroid", lambda: steps.append("check"))

    def fetch(progress=None):
        steps.append("fetch")
        return "26.11.1167.1", False

    def stage(dest):
        steps.append(("stage", dest))
        (dest / "staged").write_text("x")

    monkeypatch.setattr(google_files, "fetch", fetch)
    monkeypatch.setattr(overlay, "stage", stage)
    return steps


def test_cli_setup_checks_downloads_stages_then_runs_as_root_once(setup_steps, monkeypatch, capsys):
    calls = []

    def run_as_root(action, verbose, overlay_from=None):
        # The staged folder still exists while the root process runs.
        assert (overlay_from / "staged").is_file()
        calls.append((action, verbose, overlay_from))
        return 0

    monkeypatch.setattr(host_setup, "run_as_root", run_as_root)
    assert cli.main(["-v", "android", "setup"]) == 0
    assert setup_steps[:2] == ["check", "fetch"]
    staged = setup_steps[2][1]
    assert calls == [("install", 1, staged)]
    assert not staged.exists()  # deleted afterwards
    assert "Recess is set up" in capsys.readouterr().out


def test_cli_setup_stops_before_downloading_when_waydroid_isnt_ready(
    setup_steps, monkeypatch, capsys
):
    def check():
        raise overlay.OverlayError("the Waydroid session is running: stop it")

    monkeypatch.setattr(overlay, "check_waydroid", check)
    monkeypatch.setattr(host_setup, "run_as_root", lambda *a, **k: pytest.fail("no root step"))
    assert cli.main(["android", "setup"]) == 1
    assert setup_steps == []
    assert capsys.readouterr().err == "error: the Waydroid session is running: stop it\n"


def test_cli_remove_runs_as_root(monkeypatch, capsys):
    calls = []
    monkeypatch.setattr(host_setup, "run_as_root", lambda a, v: calls.append((a, v)) or 0)
    assert cli.main(["-v", "android", "remove"]) == 0
    assert calls == [("remove", 1)]
    assert capsys.readouterr().out


def test_cli_passes_on_a_failure_without_claiming_success(setup_steps, monkeypatch, capsys):
    monkeypatch.setattr(host_setup, "run_as_root", lambda a, v, overlay_from=None: 1)
    assert cli.main(["android", "setup"]) == 1
    assert capsys.readouterr().out == ""


def test_cli_android_needs_an_action(capsys):
    with pytest.raises(SystemExit) as exc:
        cli.main(["android"])
    assert exc.value.code == 2


def test_cli_reports_a_cancelled_prompt_without_a_traceback(user, setup_steps, capsys):
    user.code = 126
    assert cli.main(["android", "setup"]) == 1
    err = capsys.readouterr().err
    assert err.endswith("error: authentication was cancelled or failed\n")
    assert "Traceback" not in err
