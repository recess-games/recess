"""The Waydroid session, from the user's side: its status, starting it, and thawing a frozen
container.
"""

import json
import logging
import os
import subprocess
import sys
import time
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path

from recess.core import files

log = logging.getLogger(__name__)

STATUS_TIMEOUT = 30
STOP_TIMEOUT = 60
STATUS_TRIES = 3
STATUS_RETRY = 1
BRIDGE = "waydroid0"  # the bridge Waydroid's network script creates
NOT_INITIALIZED = "Waydroid is not initialized"  # what `waydroid status` prints then
# Waydroid's container service: thawing over D-Bus needs no root (`waydroid container
# unfreeze` does).
THAW = [
    "gdbus", "call", "--system",
    "--dest", "id.waydro.Container",
    "--object-path", "/ContainerManager",
    "--method", "id.waydro.ContainerManager.Unfreeze",
]  # fmt: skip


class WaydroidError(Exception):
    """Waydroid is missing, not initialized, or its session won't come up."""


@dataclass(frozen=True)
class Status:
    """`waydroid status`, parsed. Values as Waydroid prints them (RUNNING, STOPPED, FROZEN)."""

    session: str
    container: str
    ip: str | None
    initialized: bool

    @property
    def running(self) -> bool:
        return self.session == "RUNNING"

    @property
    def frozen(self) -> bool:
        return self.container == "FROZEN"


def parse_status(text: str) -> Status:
    """`waydroid status`'s `Name:<tab>value` lines. Raises WaydroidError for output cut short,
    as when the status ran while Waydroid rewrote its config."""
    if NOT_INITIALIZED in text:
        return Status("STOPPED", "STOPPED", None, initialized=False)
    fields = {}
    for line in text.splitlines():
        name, sep, value = line.partition(":")
        if sep:
            fields[name.strip()] = value.strip()
    if "Session" not in fields or "Vendor type" not in fields:
        raise WaydroidError("`waydroid status` printed no status")
    ip = fields.get("IP address")
    return Status(
        session=fields["Session"],
        container=fields.get("Container", "STOPPED"),
        ip=ip if ip and ip != "UNKNOWN" else None,
        initialized=True,
    )


def status() -> Status:
    """The session's status. A failing `waydroid status` is tried again a few times: it fails
    now and then while Waydroid rewrites its config (see parse_status)."""
    for attempt in range(1, STATUS_TRIES + 1):
        try:
            return _status_once()
        except WaydroidError as e:
            if attempt == STATUS_TRIES or isinstance(e, _Fatal):
                raise
            log.debug("%s; trying again", e)
            time.sleep(STATUS_RETRY)
    raise AssertionError("unreachable")


class _Fatal(WaydroidError):
    """Not worth another try."""


def _status_once() -> Status:
    try:
        result = subprocess.run(
            ["waydroid", "status"],
            env=host_env(),
            capture_output=True,
            text=True,
            timeout=STATUS_TIMEOUT,
            check=False,
        )
    except FileNotFoundError as e:
        raise _Fatal("Waydroid isn't installed") from e
    except subprocess.TimeoutExpired as e:
        raise _Fatal("`waydroid status` didn't answer") from e
    try:
        return parse_status(result.stdout)
    except WaydroidError as e:
        lines = result.stderr.strip().splitlines()
        if lines:  # Waydroid's traceback ends with the exception
            raise WaydroidError(f"{e}: {lines[-1]}") from None
        raise


def host_env() -> dict[str, str]:
    """Our environment without our virtualenv: `waydroid` would otherwise run on the venv's
    Python, which lacks the system modules it needs."""
    env = dict(os.environ)
    venvs = [env.pop("VIRTUAL_ENV", None)]
    if sys.prefix != sys.base_prefix:  # we run in a venv, activated or not
        venvs.append(sys.prefix)
    for name in ("VIRTUAL_ENV_PROMPT", "PYTHONHOME", "PYTHONPATH"):
        env.pop(name, None)
    own = {os.path.join(v, "bin") for v in venvs if v}
    path = env.get("PATH", "").split(os.pathsep)
    env["PATH"] = os.pathsep.join(p for p in path if os.path.normpath(p) not in own)
    return env


def network_settled(links: list[dict] | None = None, bridge: str = BRIDGE) -> bool:
    """Waydroid has finished changing the host's network: the bridge is up with its IPv4 and
    usable IPv6 link-local address, and the container's veth is up. `links`: `ip -j addr`
    output, read when not given."""
    if links is None:
        links = _ip_addr()
    br = next((link for link in links if link.get("ifname") == bridge), None)
    if br is None or "LOWER_UP" not in (br.get("flags") or []):
        return False
    addrs = br.get("addr_info") or []
    has_v4 = any(a.get("family") == "inet" for a in addrs)
    link_local = any(
        a.get("family") == "inet6" and a.get("scope") == "link" and not a.get("tentative")
        for a in addrs
    )
    veth_up = any(
        link.get("master") == bridge and "LOWER_UP" in (link.get("flags") or []) for link in links
    )
    return has_v4 and link_local and veth_up


def _ip_addr() -> list[dict]:
    try:
        result = subprocess.run(
            ["ip", "-j", "addr"], capture_output=True, text=True, timeout=5, check=False
        )
        links = json.loads(result.stdout or "[]")
    except (OSError, ValueError, subprocess.SubprocessError):
        return []
    return links if isinstance(links, list) else []


def start_session(log_path: Path) -> subprocess.Popen[bytes]:
    """Start the session in the background. `waydroid session start` runs for as long as the
    session does: in its own process session, so it outlives whoever started it."""
    log.info("starting the Waydroid session")
    log_path.parent.mkdir(parents=True, exist_ok=True)
    with open(log_path, "wb") as out:
        try:
            return subprocess.Popen(
                ["waydroid", "session", "start"],
                env=host_env(),
                stdin=subprocess.DEVNULL,
                stdout=out,
                stderr=subprocess.STDOUT,
                start_new_session=True,
            )
        except FileNotFoundError as e:
            raise WaydroidError("Waydroid isn't installed") from e


def stop_session() -> None:
    """Stop the session, and Android with it."""
    log.info("stopping the Waydroid session")
    try:
        result = subprocess.run(
            ["waydroid", "session", "stop"],
            env=host_env(),
            capture_output=True,
            text=True,
            timeout=STOP_TIMEOUT,
            check=False,
        )
    except FileNotFoundError as e:
        raise WaydroidError("Waydroid isn't installed") from e
    except subprocess.TimeoutExpired as e:
        raise WaydroidError("stopping the Waydroid session timed out") from e
    if result.returncode != 0:
        raise WaydroidError(f"stopping the Waydroid session failed: {result.stderr.strip()}")


def thaw() -> None:
    log.info("thawing the Waydroid container")
    try:
        result = subprocess.run(THAW, capture_output=True, text=True, timeout=30, check=False)
    except FileNotFoundError as e:
        raise WaydroidError("gdbus isn't installed (it comes with GLib)") from e
    except subprocess.TimeoutExpired as e:
        raise WaydroidError("thawing the container timed out") from e
    if result.returncode != 0:
        raise WaydroidError(f"thawing the container failed: {result.stderr.strip()}")


def wait_running(
    ready: Callable[[], bool],
    timeout: float,
    starter: subprocess.Popen[bytes] | None = None,
    log_path: Path | None = None,
    poll: float = 0.5,
) -> Status:
    """Wait until the session is RUNNING, the container isn't frozen, and `ready()` (e.g. the
    bridge has its address). If `starter` (our `waydroid session start`) exits first, that's
    a failure: its last output line says why."""
    deadline = time.monotonic() + timeout
    while True:
        try:
            st = status()
        except _Fatal:
            raise
        except WaydroidError as e:  # starting rewrites Waydroid's config: status may fail
            log.debug("%s", e)
            st = None
        if st is not None and st.running and not st.frozen and ready():
            return st
        if starter is not None and starter.poll() is not None:
            reason = (files.last_line(log_path) if log_path else None) or "no output"
            raise WaydroidError(f"the Waydroid session didn't start: {reason}")
        if time.monotonic() > deadline:
            raise WaydroidError(f"the Waydroid session didn't come up in {timeout:.0f} s")
        time.sleep(poll)
