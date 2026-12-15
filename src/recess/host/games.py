"""Launching and stopping an installed game.

Windowed, Android's display follows the window. Fullscreen, the game runs at the given
resolution, 9:16 for portrait games.
"""

import logging
import time
from collections.abc import Callable
from pathlib import Path

from recess.android import waydroid
from recess.android.agent import Agent
from recess.android.waydroid import WaydroidError
from recess.core import state
from recess.core.display import DisplaySettings, Size, native
from recess.host import client
from recess.host.client import Client
from recess.host.pcs_host import RequestError
from recess.proto.defs.play.games.battlestar.service.v1.proto import ipc_pb2

log = logging.getLogger(__name__)

LAUNCH_CHECK = 8  # seconds after PCS's reply to see the game's process
EXIT_GRACE = 5  # seconds for PCS's exit before force-stopping
REQUEST_TIMEOUT = 30
MOUSE_SPEED = 10  # Windows' default, on its scale of 1 to 20

_App = ipc_pb2.App
PORTRAIT = frozenset(
    {
        _App.PORTRAIT,
        _App.SENSOR_PORTRAIT,
        _App.REVERSE_PORTRAIT,
        _App.USER_PORTRAIT,
    }
)


def is_portrait(user: ipc_pb2.AndroidUserState | None, package: str) -> bool:
    """Whether PCS lists the game with a portrait main activity; unknown counts as landscape."""
    if user is None:
        return False
    for app in user.apps.installed_apps:
        if app.package_name == package:
            return app.default_screen_orientation in PORTRAIT
    return False


def launch_datagram(
    package: str, preserve: bool = False, display: DisplaySettings | None = None
) -> ipc_pb2.Datagram:
    datagram = ipc_pb2.Datagram()
    launch = datagram.launch_game_pcs_request
    launch.package_name = package
    launch.preserve_if_already_running = preserve
    if display is not None:
        # No density: PCS keeps the current one ("No display density specified").
        settings = launch.display_settings
        settings.display_size.width = display.size.width
        settings.display_size.height = display.size.height
        for size in display.available:
            settings.available_display_sizes.add(width=size.width, height=size.height)
    launch.user_id.SetInParent()  # user 0
    launch.user_mouse_speed = MOUSE_SPEED
    return datagram


def exit_datagram(package: str) -> ipc_pb2.Datagram:
    datagram = ipc_pb2.Datagram()
    datagram.exit_game_request.package_name = package
    return datagram


def android_agent() -> Agent:
    """Our service in the running session's Android."""
    st = waydroid.status()
    if not st.running or not st.ip:
        raise WaydroidError("Android isn't running")
    return Agent(st.ip)


def _wait(agent: Agent, package: str, alive: bool, seconds: float, sleep) -> bool:
    """Poll until the game's processes are (alive) or aren't; whether that happened."""
    deadline = time.monotonic() + seconds
    while True:
        if agent.running(package) == alive:
            return True
        if time.monotonic() >= deadline:
            return False
        sleep(1)


def _request(connect: Callable[[], Client], datagram: ipc_pb2.Datagram) -> None:
    kind = datagram.WhichOneof("request_body")
    with connect() as conn:
        try:
            conn.request(datagram, REQUEST_TIMEOUT)
        except (TimeoutError, RequestError) as e:
            log.warning("%s: %s", kind, e)  # the process check tells what happened


def portrait_size(landscape: DisplaySettings) -> DisplaySettings:
    """9:16 at the same height, the width rounded down to a multiple of 8."""
    height = landscape.size.height
    return native(Size(height * 9 // 16 // 8 * 8, height))


def launch(
    package: str,
    connect: Callable[[], Client] = lambda: client.connect(start=False),
    agent_factory: Callable[[], Agent] = android_agent,
    sleep: Callable[[float], None] = time.sleep,
    display: DisplaySettings | None = None,
    window: str | None = None,
    state_path: Path | None = None,
) -> bool:
    """Start the game in `window` mode (saved for later launches), else its saved mode. True once
    the game has a process. Raises DaemonError, Disconnected, AgentError or WaydroidError when
    Android or PCS can't be reached."""
    if window is not None:
        state.set_window_mode(package, window, state_path)
    fullscreen = (window or state.window_mode(package, state_path)) == state.FULLSCREEN
    agent = agent_factory()
    agent.prepare_launch(package, windowed=not fullscreen)
    if not fullscreen:
        log.info("%s: windowed, at the window's size", package)
        display = None
    elif display is not None:
        with connect() as conn:
            if is_portrait(conn.status().user, package):
                display = portrait_size(display)
    for preserve in (False, True):
        log.info(
            "%s: asking Android to launch it%s%s",
            package,
            f" at {display.size}" if display is not None else "",
            " again" if preserve else "",
        )
        _request(connect, launch_datagram(package, preserve, display))
        if _wait(agent, package, True, LAUNCH_CHECK, sleep):
            log.info("%s: running", package)
            return True
    log.error("%s: didn't start", package)
    return False


def stop(
    package: str,
    connect: Callable[[], Client] = lambda: client.connect(start=False),
    agent_factory: Callable[[], Agent] = android_agent,
    sleep: Callable[[float], None] = time.sleep,
) -> bool:
    """End the game and every process of it; True once none is left."""
    agent = agent_factory()
    log.info("%s: asking Android to close it", package)
    _request(connect, exit_datagram(package))
    if _wait(agent, package, False, EXIT_GRACE, sleep):
        return True
    log.info("%s: still running: force-stopping it", package)
    agent.stop(package)
    return _wait(agent, package, False, EXIT_GRACE, sleep)
