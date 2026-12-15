"""Talking to the PCS daemon, starting it when it isn't running."""

import logging
import socket
import subprocess
import sys
import time
from collections.abc import Iterator
from pathlib import Path
from typing import Self

from recess.core import files
from recess.host.control import (
    DEFAULT_TIMEOUT,
    Answer,
    BadMessage,
    Command,
    Failure,
    Replies,
    Request,
    StateAnswer,
    Status,
    Subscribe,
    decode_answer,
    encode_command,
    socket_path,
)
from recess.host.pcs import Disconnected
from recess.host.pcs_host import AndroidState, UnknownMessage
from recess.proto.defs.play.games.battlestar.service.v1.proto import ipc_pb2

log = logging.getLogger(__name__)

STATUS_TIMEOUT = 10
START_TIMEOUT = 30  # long enough for a daemon that's stopping Android to finish
RESPAWN_DELAY = 0.5
# Added to a request's own timeout, so ours only fires when the daemon itself is stuck.
REPLY_MARGIN = 5


class DaemonError(Exception):
    """The daemon couldn't be reached or started, went away, or answered nonsense."""


# A daemon failure comes back as the exception it was over there.
_FAILURES: dict[str, type[Exception]] = {
    "Disconnected": Disconnected,
    "UnknownMessage": UnknownMessage,
    "TimeoutError": TimeoutError,
}


class Client:
    """One connection to the daemon. After any DaemonError, close it and connect again: the
    stream may be partway through a line."""

    def __init__(self, sock: socket.socket):
        self._sock = sock
        self._lines = sock.makefile("rb")
        self._streaming = False

    def __enter__(self) -> Self:
        return self

    def __exit__(self, *exc: object) -> None:
        self.close()

    def close(self) -> None:
        self._lines.close()
        self._sock.close()

    def interrupt(self) -> None:
        """From another thread: end a subscribe() that's waiting for the next change (it
        raises DaemonError). close() alone wouldn't wake it."""
        try:
            self._sock.shutdown(socket.SHUT_RDWR)
        except OSError:
            pass  # already closed

    def status(self) -> AndroidState:
        answer = self._ask(Status(), STATUS_TIMEOUT)
        if not isinstance(answer, StateAnswer):
            raise DaemonError(f"unexpected answer to status: {answer}")
        return answer.state

    def request(
        self, datagram: ipc_pb2.Datagram, timeout: float = DEFAULT_TIMEOUT
    ) -> list[ipc_pb2.Datagram]:
        """PCS's replies, the terminal one last. Raises what PcsHost.request() raises over in
        the daemon (Disconnected, UnknownMessage, TimeoutError), or DaemonError."""
        answer = self._ask(Request(datagram, timeout), timeout + REPLY_MARGIN)
        if not isinstance(answer, Replies):
            raise DaemonError(f"unexpected answer to a request: {answer}")
        return answer.replies

    def subscribe(self) -> Iterator[AndroidState]:
        """The current state, then every change, for as long as the caller iterates. The
        connection streams from then on: use another Client for commands."""
        if self._streaming:
            raise DaemonError("this connection is already subscribed")
        self._sock.settimeout(STATUS_TIMEOUT)
        self._send(Subscribe())
        self._streaming = True
        first = True
        while True:
            answer = self._read()
            if first:  # the current state came: from now on, changes come when they come
                self._sock.settimeout(None)
                first = False
            if not isinstance(answer, StateAnswer):
                raise DaemonError(f"unexpected answer while subscribed: {answer}")
            yield answer.state

    def _ask(self, command: Command, timeout: float) -> Answer:
        if self._streaming:
            raise DaemonError("this connection is subscribed: open another for commands")
        self._sock.settimeout(timeout)
        self._send(command)
        return self._read()

    def _send(self, command: Command) -> None:
        try:
            self._sock.sendall(encode_command(command))
        except OSError as e:
            raise DaemonError(f"the daemon went away: {e}") from e

    def _read(self) -> Answer:
        try:
            line = self._lines.readline()
        except TimeoutError as e:  # before OSError: it's one
            raise DaemonError("the daemon didn't answer") from e
        except OSError as e:
            raise DaemonError(f"the daemon went away: {e}") from e
        if not line:
            raise DaemonError("the daemon closed the connection")
        try:
            answer = decode_answer(line)
        except BadMessage as e:
            raise DaemonError(f"bad answer from the daemon: {e}") from e
        if isinstance(answer, Failure):
            raise _FAILURES.get(answer.kind, DaemonError)(answer.error)
        return answer


def connect(start: bool = True, timeout: float = START_TIMEOUT) -> Client:
    """A connection to the daemon, starting one first if none is running (and `start`)."""
    path = socket_path()
    try:
        return Client(_connect(path))
    except (FileNotFoundError, ConnectionRefusedError) as e:
        if not start:
            raise DaemonError("the PCS daemon isn't running") from e

    log_path = daemon_log()
    proc = _start_daemon(log_path)
    started = time.monotonic()
    deadline = started + timeout
    while True:
        try:
            return Client(_connect(path))
        except (FileNotFoundError, ConnectionRefusedError):
            pass
        code = proc.poll()
        # 0 means another daemon holds the lock: it won the start race and will be up shortly,
        # or it's on its way out, and ours can start once it has gone.
        if code is not None and code != 0:
            reason = files.last_line(log_path) or "no log"
            raise DaemonError(f"the PCS daemon didn't start: {reason}")
        if code == 0 and time.monotonic() - started > RESPAWN_DELAY:
            proc, started = _start_daemon(log_path), time.monotonic()
        if time.monotonic() > deadline:
            raise DaemonError(f"the PCS daemon didn't come up in {timeout} s (see {log_path})")
        time.sleep(0.05)


def daemon_log() -> Path:
    """The daemon's log, rewritten at each start."""
    return files.cache_dir() / "daemon.log"


def _connect(path: Path) -> socket.socket:
    sock = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
    try:
        sock.connect(str(path))
    except OSError:
        sock.close()
        raise
    return sock


def _start_daemon(log_path: Path) -> subprocess.Popen[bytes]:
    """In its own process session: Ctrl-C on the command that started it, or closing that
    terminal, doesn't reach it. Same Python, so the same installation."""
    log.info("starting the PCS daemon")
    return subprocess.Popen(
        [sys.executable, "-m", "recess.host.daemon", "-v", "--log", str(log_path)],
        stdin=subprocess.DEVNULL,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        start_new_session=True,
    )
