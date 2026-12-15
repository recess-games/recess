"""Our own service inside Android: tells which installed packages are games and which of them
run, and does the few things PCS can't. It's part of our image (recess-games/android-image);
HostLink.java there describes the messages.
"""

import json
import socket
from collections.abc import Iterator
from dataclasses import dataclass

PORT = 50052  # HostLink.PORT
TIMEOUT = 10
WATCH_TIMEOUT = 30  # the state is repeated every 10 s even when nothing changes
MAX_LINE = 1 << 20


class AgentError(Exception):
    """Android can't be reached, or it refused or failed a request."""


@dataclass(frozen=True)
class Game:
    """An installed game."""

    package: str
    version_code: int
    installed_ms: int  # first install, ms since the epoch


@dataclass(frozen=True)
class AgentState:
    booted: bool
    pcs_ready: bool  # PCS has the system services it needs
    native_bridge: str  # Android's properties, for translation.arm_translation
    abis: str
    games: tuple[Game, ...]
    running: tuple[str, ...]  # the games that have a process


class Agent:
    def __init__(self, address: str, port: int = PORT):
        self.address = address
        self._port = port

    def watch(self) -> Iterator[AgentState]:
        """Android's state now, then again whenever it changes (and now and then when it
        doesn't), until the connection ends: then AgentError."""
        with self._connect() as sock:
            try:
                _send(sock, {"cmd": "watch"})
                sock.settimeout(WATCH_TIMEOUT)
                with sock.makefile("rb") as lines:
                    while True:
                        yield _state(_receive(lines))
            except OSError as e:
                raise self._unreachable(e) from e

    def booted(self) -> bool:
        """Android has finished booting. False while it can't be reached, too."""
        states = self.watch()
        try:
            return next(states).booted
        except AgentError:
            return False
        finally:
            states.close()  # type: ignore[attr-defined]  # a generator: closes the connection

    def running(self, package: str) -> bool:
        """Whether `package` has a process: its own, or an extra one (`package:name`)."""
        return self._request({"cmd": "running", "package": package}).get("running") is True

    def prepare_launch(self, package: str, windowed: bool) -> None:
        """To call before asking PCS for the game: Waydroid shows this game's windows, the next
        one plain or fullscreen. Windowed, Android's display follows the window's size again."""
        self._request({"cmd": "prepare_launch", "package": package, "windowed": windowed})

    def stop(self, package: str) -> None:
        """Force-stop an app."""
        self._request({"cmd": "stop", "package": package})

    def restart_pcs(self) -> None:
        self._request({"cmd": "restart_pcs"})

    def _request(self, request: dict) -> dict:
        with self._connect() as sock:
            try:
                _send(sock, request)
                with sock.makefile("rb") as lines:
                    answer = _receive(lines)
            except OSError as e:
                raise self._unreachable(e) from e
        if answer.get("ok") is not True:
            raise AgentError(f"Android failed {request['cmd']}: {answer.get('error')}")
        return answer

    def _connect(self) -> socket.socket:
        try:
            return socket.create_connection((self.address, self._port), TIMEOUT)
        except OSError as e:
            raise self._unreachable(e) from e

    def _unreachable(self, error: OSError) -> AgentError:
        return AgentError(
            f"can't reach Recess's service in Android ({self.address}:{self._port}): {error}"
        )


def _send(sock: socket.socket, message: dict) -> None:
    sock.sendall(json.dumps(message).encode() + b"\n")


def _receive(lines) -> dict:
    line = lines.readline(MAX_LINE)
    if not line.endswith(b"\n"):
        raise AgentError("Recess's service in Android closed the connection")
    try:
        message = json.loads(line)
    except ValueError as e:
        raise AgentError(f"not an answer from Recess's service in Android: {e}") from e
    if not isinstance(message, dict):
        raise AgentError("not an answer from Recess's service in Android")
    return message


def _state(message: dict) -> AgentState:
    try:
        return AgentState(
            booted=message["booted"],
            pcs_ready=message["pcs_ready"],
            native_bridge=message["native_bridge"],
            abis=message["abis"],
            games=tuple(
                sorted(
                    (
                        Game(app["package"], app["version_code"], app["installed_ms"])
                        for app in message["apps"]
                    ),
                    key=lambda game: game.package,
                )
            ),
            running=tuple(sorted(message["running"])),
        )
    except (KeyError, TypeError) as e:
        raise AgentError(f"not Android's state: {e!r}") from e
