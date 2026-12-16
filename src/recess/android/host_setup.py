"""Host setup for Waydroid, once per machine, as root.

Three files into /etc, then the commands that load them:
- an nftables rule, applied at boot by a systemd unit before the container starts, that
  redirects PCS's connections to 10.0.2.2:50050-50051 to this machine;
- a udev rule that hides Android's APEX loop devices from udisks (no "mount disk?" prompts);
- with ufw active, rules that let the container get DHCP, DNS, internet and reach PCS's ports.
  Only the rules setup actually added are recorded (etc/recess/ufw-rules.json) and removed:
  rules the user had before stay, or removing setup would cut the container's network.

With `--overlay DIR`, install first copies the Android files the CLI staged in DIR into
Waydroid's overlay folder (overlay.install); remove deletes them again (overlay.remove).

Every step can be repeated, so a failed run is fixed by running it again. The CLI starts this
module as root through pkexec: one password prompt, and only this module runs as root.
"""

import json
import logging
import os
import shutil
import subprocess
import sys
from importlib.resources import files
from pathlib import Path

from recess.android import container, overlay

log = logging.getLogger(__name__)

UNIT = "recess-pcs-redirect.service"
FILES = (
    ("pcs-redirect.nft", "etc/recess/"),
    (UNIT, "etc/systemd/system/"),
    ("99-waydroid-udisks-ignore.rules", "etc/udev/rules.d/"),
)
UFW_RULES = (
    ("allow", "in", "on", "waydroid0", "to", "any", "port", "67", "proto", "udp"),
    ("allow", "in", "on", "waydroid0", "to", "any", "port", "53"),
    ("route", "allow", "in", "on", "waydroid0"),
    ("route", "allow", "out", "on", "waydroid0"),
    (
        "allow",
        "in",
        "on",
        "waydroid0",
        "to",
        "any",
        "port",
        "50050:50051",
        "proto",
        "tcp",
    ),
)

# The ufw rules this setup added (not the ones that were there already), as JSON lists.
UFW_RECORD = "etc/recess/ufw-rules.json"


def _data(name: str) -> bytes:
    return files("recess.android").joinpath(name).read_bytes()


def _run(*cmd: str, check: bool = True) -> subprocess.CompletedProcess[str]:
    """Run a system command, and log it."""
    log.info("running: %s", " ".join(cmd))
    return subprocess.run(cmd, check=check, capture_output=True, text=True)


def _ufw_active() -> bool:
    """True when ufw is installed and enabled. Needs root: ufw refuses to report otherwise."""
    if shutil.which("ufw") is None:
        return False
    return "Status: active" in _run("ufw", "status", check=False).stdout


def _rule_added(output: str) -> bool:
    """Whether `ufw <rule>` added anything: it prints "Skipping adding existing rule" for each of
    IPv4 and IPv6 that it already had, and "Rule added"/"Rules updated" otherwise."""
    lines = [line.strip() for line in output.splitlines() if line.strip()]
    return any(not line.startswith("Skipping") for line in lines)


def _read_record(path: Path) -> list[tuple[str, ...]]:
    try:
        return [tuple(rule) for rule in json.loads(path.read_text())]
    except FileNotFoundError:
        return []


def _write_record(path: Path, rules: list[tuple[str, ...]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps([list(rule) for rule in rules], indent=1) + "\n")
    path.chmod(0o644)


def _require_root() -> None:
    if os.geteuid() != 0:
        raise PermissionError("this needs root")


def install(root: Path = Path("/"), overlay_from: Path | None = None) -> None:
    """Install the files under `root` and load them: udev, systemd, then ufw. With
    `overlay_from`, first copy the staged Android files into Waydroid's overlay folder."""
    _require_root()
    if overlay_from is not None:
        overlay.install(overlay_from, root)
    container.install(root)
    for name, folder in FILES:
        dest = root / folder / name
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(_data(name))
        dest.chmod(0o644)

    _run("udevadm", "control", "--reload-rules")
    # Re-run the rules on loop devices that exist already, so they're hidden without a reboot.
    _run(
        "udevadm",
        "trigger",
        "--subsystem-match=block",
        "--sysname-match=loop*",
        "--action=change",
    )
    _run("systemctl", "daemon-reload")
    _run("systemctl", "enable", UNIT)
    # restart, not start: on a second run start is a no-op and a changed rule wouldn't load.
    _run("systemctl", "restart", UNIT)
    if _ufw_active():
        record = root / UFW_RECORD
        # Rules added by an earlier run show up as existing now: keep them in the record.
        added = _read_record(record)
        for rule in UFW_RULES:
            if _rule_added(_run("ufw", *rule).stdout) and rule not in added:
                added.append(rule)
                _write_record(record, added)  # after each, so a failed run still records it
    # Fails (CalledProcessError) if the redirect isn't in place after all.
    _run("nft", "list", "table", "ip", "recess_pcs")


def remove(root: Path = Path("/")) -> None:
    """Undo install(). Safe to run when nothing, or only part, is installed."""
    _require_root()
    # Stop before deleting the unit file: stopping runs ExecStop, which drops the nft table.
    _run("systemctl", "disable", "--now", UNIT, check=False)
    # Only what install() added. ufw deletes rules whether or not it's active.
    record = root / UFW_RECORD
    added = _read_record(record)
    if added and shutil.which("ufw") is not None:
        for rule in added:
            _run("ufw", "--force", "delete", *rule, check=False)
    for name, folder in FILES:
        (root / folder / name).unlink(missing_ok=True)
    record.unlink(missing_ok=True)
    overlay.remove(root)
    container.remove(root)
    try:
        (root / "etc/recess").rmdir()
    except OSError:  # missing, or holds something that isn't ours
        pass

    _run("systemctl", "daemon-reload")
    _run("udevadm", "control", "--reload-rules")


ACTIONS = {"install": install, "remove": remove}

# pkexec's own exit codes: the user dismissed the prompt or failed to authenticate (126), or
# polkit refused (127). Anything else is the module's exit code.
PKEXEC_DISMISSED = 126
PKEXEC_NOT_AUTHORIZED = 127


def _act(action: str, overlay_from: Path | None) -> None:
    if overlay_from is None:
        ACTIONS[action]()
    else:
        ACTIONS[action](overlay_from=overlay_from)


def run_as_root(action: str, verbose: int = 0, overlay_from: Path | None = None) -> int:
    """Run `action` as root: directly when already root, otherwise once through pkexec.
    `overlay_from` (install only): the folder overlay.stage() filled.

    Returns the exit code. The root process prints its own errors.
    """
    if action not in ACTIONS:
        raise ValueError(f"unknown action {action!r}")
    if overlay_from is not None and action != "install":
        raise ValueError("only install takes overlay files")
    if os.geteuid() == 0:
        _act(action, overlay_from)
        return 0
    pkexec = shutil.which("pkexec")
    if pkexec is None:
        raise PermissionError("this needs root and pkexec isn't installed: run it with sudo")
    # Absolute interpreter (pkexec clears PATH and the environment), and -I so root never
    # imports from the current folder or PYTHON* variables.
    cmd = [pkexec, sys.executable, "-I", "-m", __name__, action, *["-v"] * verbose]
    if overlay_from is not None:
        cmd += ["--overlay", str(Path(overlay_from).resolve())]
    log.info("running: %s", " ".join(cmd))
    code = subprocess.run(cmd, check=False).returncode
    if code == PKEXEC_DISMISSED:
        raise PermissionError("authentication was cancelled or failed")
    if code == PKEXEC_NOT_AUTHORIZED:
        raise PermissionError("not authorized to run this as root")
    return code


def main(argv: list[str] | None = None) -> int:
    """Entry point of the root process: `install [--overlay DIR]` or `remove`, optionally `-v`."""
    args = list(sys.argv[1:] if argv is None else argv)
    action = args.pop(0) if args else ""
    overlay_from = None
    if action == "install" and "--overlay" in args:
        i = args.index("--overlay")
        if i + 1 < len(args):
            overlay_from = Path(args[i + 1])
            del args[i : i + 2]
    if action not in ACTIONS or any(a != "-v" for a in args):
        print(f"usage: {__name__} install [--overlay DIR] | remove [-v ...]", file=sys.stderr)
        return 2
    level = logging.INFO if "-v" in args else logging.WARNING
    logging.basicConfig(level=level, format="%(levelname)s %(name)s: %(message)s")
    try:
        _act(action, overlay_from)
    except overlay.OverlayError as e:
        print(f"error: {e}", file=sys.stderr)
        return 1
    except subprocess.CalledProcessError as e:
        print(f"error: `{' '.join(e.cmd)}` failed: {(e.stderr or '').strip()}", file=sys.stderr)
        return 1
    except OSError as e:
        print(f"error: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
