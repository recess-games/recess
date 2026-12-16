"""The PCS daemon: brings the Waydroid session up, listens for PCS on its bridge, and serves
both to the rest of recess over a Unix socket. It also adds the signed-in account to Android,
follows the installed games, and stops Android once nothing uses it. Started on demand; one per
user.
"""

import argparse
import fcntl
import logging
import os
import queue
import select
import signal
import socketserver
import sys
import threading
import time
from collections.abc import Callable, Iterator
from contextlib import contextmanager
from pathlib import Path
from typing import cast

from recess.android import container, waydroid
from recess.android.agent import Agent, AgentError
from recess.android.waydroid import WaydroidError
from recess.core import credentials, files, state
from recess.core.credentials import Credentials
from recess.core.logs import log_level
from recess.host import pcs
from recess.host.accounts import AccountAdder
from recess.host.apps import AndroidWatcher
from recess.host.control import (
    Answer,
    BadMessage,
    Failure,
    Replies,
    Request,
    StateAnswer,
    Status,
    Subscribe,
    decode_command,
    encode_answer,
    socket_path,
)
from recess.host.pcs import Disconnected
from recess.host.pcs_host import AndroidState, PcsHost, RequestError, Session
from recess.host.readiness import account
from recess.proto.defs.play.games.battlestar.service.v1.proto import ipc_pb2

# Not __name__: that's "__main__" when run with -m.
log = logging.getLogger("recess.host.daemon")

# A subscriber's connection is checked this often while nothing changes, so a client that
# went away doesn't keep its thread until the next change.
IDLE_CHECK = 5
SEND_TIMEOUT = 10
STOP_SIGNALS = {signal.SIGTERM, signal.SIGINT}
SESSION_TIMEOUT = 120  # from `waydroid session start` to the bridge having its address
CHECK_INTERVAL = 5  # how often the keeper looks at the session and PCS
BOOT_CHECK_INTERVAL = 2  # ...and while PCS is away, so the boot's progress shows as it goes
# Android booted, PCS still away: this long before restarting it. Longer on a boot we started,
# since PCS itself starts some time after boot completes.
PCS_GRACE = 4
PCS_GRACE_FRESH_BOOT = 30
RESTART_BACKOFF = 60  # between PCS restarts
# PCS asks the Play Store for the account's token only once, and that can fail. Restarted, it asks
# again.
TOKEN_GRACE = 30
TOKEN_BACKOFF_MAX = 900  # the wait doubles up to this
FAILED_LINGER = 5  # a daemon that couldn't bring Android up stays this long, then exits
DRAIN_TIMEOUT = 5  # at shutdown, for answers still being sent


class AlreadyRunning(Exception):
    """Another daemon holds the lock."""


def handle_command(host: PcsHost, command: Status | Request) -> Answer:
    """One command's answer. Everything but subscribe, which streams."""
    match command:
        case Status():
            return StateAnswer(host.state())
        case Request(datagram, timeout):
            try:
                return Replies(host.request(datagram, timeout))
            except (Disconnected, RequestError, TimeoutError) as e:
                return Failure.of(e)


INSTALLING = {"pending", "downloading", "installing", "canceling"}


class IdleStop:
    """Android stops once no client, no game and no install has used it for a while (the user's
    idle_stop_minutes; 0: never)."""

    def __init__(
        self,
        host: PcsHost,
        clients: Callable[[], bool],
        close: Callable[[], bool],
        clock: Callable[[], float] = time.monotonic,
    ):
        """`clients`: whether any was here since the last call. `close`: let no more in, unless
        one is here now (False)."""
        self._host = host
        self._clients = clients
        self._close = close
        self._clock = clock
        self._last_use = clock()

    def due(self) -> bool:
        """Time to stop: no client gets in any more. To call every few seconds."""
        now = self._clock()
        clients = self._clients()  # always asked: it starts the next period
        if clients or in_use(self._host.state()):
            self._last_use = now
            return False
        delay = _idle_delay()
        return 0 < delay <= now - self._last_use and self._close()


def in_use(android: AndroidState) -> bool:
    if android.running:
        return True
    sessions = android.user.android_install_sessions.install_sessions if android.user else ()
    return any(s.WhichOneof("status") in INSTALLING for s in sessions)


def _idle_delay() -> float:
    """In seconds. Read every time, so a change counts at once."""
    try:
        return state.load().idle_stop_minutes * 60
    except (OSError, ValueError) as e:
        log.debug("the idle stop's delay: %s", e)
        return state.IDLE_STOP_MINUTES * 60


class _Handler(socketserver.StreamRequestHandler):
    """One client connection: commands, one line each, until it closes or subscribes."""

    @property
    def _server(self) -> "_Server":
        # socketserver sets self.server to the server that accepted us: always a _Server here
        return cast(_Server, self.server)

    @property
    def _host(self) -> PcsHost:
        return self._server.host

    def handle(self) -> None:
        if not self._server.enter():
            return  # Android is about to stop: the client starts a new daemon
        try:
            self._converse()
        finally:
            self._server.leave()

    def _converse(self) -> None:
        try:
            for line in self.rfile:
                try:
                    command = decode_command(line)
                except BadMessage as e:
                    self._send(Failure.of(e))
                    continue
                if isinstance(command, Subscribe):
                    self._stream()
                    return
                with self._server.answering():
                    self._send(handle_command(self._host, command))
        except OSError as e:  # the client went away mid-answer, or reset the connection
            log.debug("client left: %s", e)

    def _send(self, answer: Answer) -> None:
        self.wfile.write(encode_answer(answer))
        self.wfile.flush()

    def _stream(self) -> None:
        """The current state, then every change, until the client goes away."""
        changes: queue.Queue[AndroidState] = queue.Queue()
        unsubscribe = self._host.subscribe(changes.put)
        # A client that stops reading fills the socket buffer and blocks sendall(): give up
        # on it after a while, rather than holding this thread and an ever-growing queue.
        self.connection.settimeout(SEND_TIMEOUT)
        try:
            self._send(StateAnswer(self._host.state()))
            while True:
                try:
                    change = changes.get(timeout=IDLE_CHECK)
                except queue.Empty:
                    if self._client_gone():
                        return
                    continue
                self._send(StateAnswer(change))
        except OSError as e:  # closed, reset, or too slow: all mean the client is gone
            log.debug("subscriber left: %s", e)
        finally:
            unsubscribe()

    def _client_gone(self) -> bool:
        """Readable and empty means the subscriber closed. Whatever else it sent is dropped."""
        # select, not MSG_DONTWAIT: with the send timeout set, Python would wait it out.
        readable, _, _ = select.select([self.connection], [], [], 0)
        if not readable:
            return False  # nothing to read: still there
        try:
            # Read, don't peek: a peek would never see the end of the stream behind the data.
            return self.connection.recv(4096) == b""
        except OSError:
            return True


class _Server(socketserver.ThreadingUnixStreamServer):
    daemon_threads = True  # streaming clients mustn't keep the process alive

    def __init__(self, path: Path, host: PcsHost):
        self.host = host
        self._answering = 0
        self._answered = threading.Condition()
        self._clients = 0
        self._used = False  # a client was here since the last take_used()
        self._closed = False
        self._clients_lock = threading.Lock()
        super().__init__(str(path), _Handler)

    def enter(self) -> bool:
        with self._clients_lock:
            if self._closed:
                return False
            self._clients += 1
            self._used = True
            return True

    def leave(self) -> None:
        with self._clients_lock:
            self._clients -= 1

    def take_used(self) -> bool:
        with self._clients_lock:
            used = self._used or self._clients > 0
            self._used = False
            return used

    def close_if_unused(self) -> bool:
        with self._clients_lock:
            if self._used or self._clients:
                return False
            self._closed = True
            return True

    @contextmanager
    def answering(self) -> Iterator[None]:
        """Around one command's answer, so shutdown can wait for answers still being given."""
        with self._answered:
            self._answering += 1
        try:
            yield
        finally:
            with self._answered:
                self._answering -= 1
                self._answered.notify_all()

    def wait_answered(self, timeout: float) -> bool:
        with self._answered:
            return self._answered.wait_for(lambda: self._answering == 0, timeout)


class ControlServer:
    """The daemon's socket. The caller holds the daemon lock (hold_lock): that's what makes
    removing a socket file left behind safe."""

    def __init__(self, host: PcsHost, path: Path | None = None):
        self.path = path or socket_path()
        # The lock is ours, so a socket file left here is from a daemon that died.
        self.path.unlink(missing_ok=True)
        old_umask = os.umask(0o077)  # remove group and others: the socket is this user's only
        try:
            self._server = _Server(self.path, host)
        finally:
            os.umask(old_umask)

    def serve_forever(self) -> None:
        self._server.serve_forever()

    def shutdown(self) -> None:
        """From another thread: stop serving, remove the socket."""
        self._server.shutdown()
        self._server.server_close()
        self.path.unlink(missing_ok=True)

    def take_used(self) -> bool:
        """Whether a client was connected at any time since the last call."""
        return self._server.take_used()

    def close_if_unused(self) -> bool:
        """Let no more clients in, unless one came since take_used(); whether it's closed now."""
        return self._server.close_if_unused()

    def drain(self, timeout: float = DRAIN_TIMEOUT) -> bool:
        """Wait until every command being answered has its answer sent; False on timeout."""
        return self._server.wait_answered(timeout)


def hold_lock(path: Path) -> int:
    """The daemon lock: AlreadyRunning if another daemon holds it. Released when the returned
    fd is closed or the process ends. Taken first, before PCS's ports are bound."""
    path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    fd = os.open(path, os.O_RDWR | os.O_CREAT, 0o600)
    try:
        fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except BlockingIOError:
        os.close(fd)
        raise AlreadyRunning(f"another daemon is running ({path})") from None
    return fd


class Android:
    """Brings the Waydroid session up, listens for PCS on its bridge, then keeps watch: thaws
    a frozen container, restarts a PCS that gave up or is stuck without a token, and stops the
    daemon when the session ends or nothing has used Android for a while. Its phases reach
    clients through host.set_session()."""

    def __init__(
        self,
        host: PcsHost,
        request_stop: Callable[[str], None],
        clock: Callable[[], float] = time.monotonic,
        idle: Callable[[], bool] = lambda: False,
        load_credentials: Callable[[], Credentials | None] = credentials.load,
    ):
        self._host = host
        self._request_stop = request_stop
        self._load_credentials = load_credentials
        self._idle = idle
        self._clock = clock
        self._agent: Agent | None = None
        self._booted_without_pcs: float | None = None  # when we first saw that
        self._no_token_since: float | None = None
        self._token_wait = TOKEN_GRACE
        self._last_restart: float | None = None
        self._fresh_boot = False  # we started the session, and PCS hasn't connected since
        self.failed = False
        self.idle = False  # unused for long enough: the session goes with the daemon

    @property
    def agent(self) -> Agent | None:
        """Our service in the running session's Android; None until it has an address."""
        return self._agent

    def run(self, stop: threading.Event) -> None:
        """The keeper thread: bring Android up, then check on it until `stop`."""
        if not self.bring_up():
            # Stay a moment, so the client that started us can read why; then go, so the
            # next command tries again from scratch.
            if not stop.wait(FAILED_LINGER):
                self._request_stop("Android couldn't be brought up")
            return
        if not self.check():  # at once: PCS may have given up long ago
            return
        while not stop.wait(CHECK_INTERVAL if self._host.connected else BOOT_CHECK_INTERVAL):
            if not self.check():
                return
            if self._idle():
                self.idle = True
                self._request_stop("nothing has used Android for a while")
                return

    def bring_up(self) -> bool:
        host = self._host
        try:
            st = waydroid.status()
            if not st.initialized:
                raise WaydroidError(
                    "Waydroid isn't initialized: run `sudo waydroid init`, then "
                    "`recess android setup`"
                )
            if not container.is_set_up():
                log.warning("%s", container.SETUP_NEEDED)
            starter = None
            if not st.running:
                host.set_session(Session.STARTING)
                starter = waydroid.start_session(session_log())
                self._fresh_boot = True
            elif st.frozen:
                host.set_session(Session.STARTING)
                waydroid.thaw()
            st = waydroid.wait_running(_network_ready, SESSION_TIMEOUT, starter, session_log())
            try:
                host.start()
            except OSError as e:
                raise WaydroidError(f"can't listen for PCS: {e}") from e
        except WaydroidError as e:
            log.error("%s", e)
            self.failed = True
            host.set_session(Session.FAILED, str(e))
            return False
        self._agent = Agent(st.ip) if st.ip else None
        host.set_session(Session.RUNNING)
        log.info("the Waydroid session is running; waiting for PCS")
        return True

    def check(self) -> bool:
        """One look at the session. False once it has ended: the daemon is stopping."""
        try:
            st = waydroid.status()
        except WaydroidError as e:
            log.warning("checking the Waydroid session: %s", e)
            return True
        if not st.running:
            self._host.set_session(Session.STOPPED)
            self._request_stop("the Waydroid session stopped")
            return False
        if st.frozen:
            try:
                waydroid.thaw()
            except WaydroidError as e:
                log.warning("%s", e)
        if st.ip and (self._agent is None or self._agent.address != st.ip):
            self._agent = Agent(st.ip)
        self._keep_pcs()
        return True

    def _keep_pcs(self) -> None:
        """PCS gives up connecting after about 4 minutes and never reconnects: once Android has
        booted and PCS has stayed away for PCS_GRACE, restart it."""
        now = self._clock()
        if self._host.connected:
            self._booted_without_pcs = None
            self._fresh_boot = False
            self._keep_token(now)
            return
        self._no_token_since = None
        if self._booted_without_pcs is None:
            if self._agent is not None and self._agent.booted():
                self._booted_without_pcs = now
            return
        grace = PCS_GRACE_FRESH_BOOT if self._fresh_boot else PCS_GRACE
        if now - self._booted_without_pcs >= grace:
            self._restart_pcs(now, "PCS hasn't connected")

    def _keep_token(self, now: float) -> None:
        android = self._host.state()
        signed_in = self._signed_in(android)
        if signed_in is None:
            self._no_token_since = None  # AccountAdder's job
        elif signed_in.battlestar_consistency_token:
            self._no_token_since = None
            self._token_wait = TOKEN_GRACE
        elif self._no_token_since is None:
            self._no_token_since = now
        elif (
            now - self._no_token_since >= self._token_wait
            and not in_use(android)
            and self._restart_pcs(now, "PCS has no token for the account")
        ):
            self._no_token_since = None
            self._token_wait = min(self._token_wait * 2, TOKEN_BACKOFF_MAX)

    def _signed_in(self, android: AndroidState) -> ipc_pb2.AccountInfo | None:
        try:
            creds = self._load_credentials()
        except ValueError:  # AccountAdder reports it
            return None
        return account(android, creds.email) if creds is not None else None

    def _restart_pcs(self, now: float, why: str) -> bool:
        if self._last_restart is not None and now - self._last_restart < RESTART_BACKOFF:
            return False
        if self._agent is None:
            return False
        try:
            self._agent.restart_pcs()
        except AgentError as e:
            log.warning("restarting PCS: %s", e)
            return False
        self._last_restart = now
        log.info("%s: restarted it", why)
        return True


def _network_ready() -> bool:
    """PCS's bridge has its address, and Waydroid is done changing the host's network: the store
    waits for that, since Chromium aborts loads when the network changes."""
    try:
        pcs.bridge_address()
    except OSError:
        return False
    return waydroid.network_settled()


def session_log() -> Path:
    return files.cache_dir() / "waydroid-session.log"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="python -m recess.host.daemon",
        description="Serve PCS to the rest of recess. Started on demand; rarely run by hand.",
    )
    parser.add_argument("-v", "--verbose", action="count", default=0)
    parser.add_argument("--log", type=Path, help="log here (fresh at each start), not stderr")
    args = parser.parse_args(argv)
    log_format = "%(asctime)s %(levelname)s %(name)s: %(message)s"
    logging.basicConfig(level=log_level(args.verbose), format=log_format)

    path = socket_path()
    try:
        lock = hold_lock(path.with_suffix(".lock"))
    except AlreadyRunning as e:
        log.info("%s", e)  # lost a start race, or started twice: the other one serves
        return 0
    if args.log:  # only now: the lock makes us the one daemon that writes it
        args.log.parent.mkdir(parents=True, exist_ok=True)
        logging.basicConfig(
            level=log_level(args.verbose),
            format=log_format,
            handlers=[logging.FileHandler(args.log, mode="w")],
            force=True,  # replaces the stderr set-up from before the lock
        )
    try:
        return _serve(path)
    finally:
        os.close(lock)  # last: a new daemon mustn't start while we still hold PCS's ports


def _stop_self(reason: str) -> None:
    log.info("%s: stopping", reason)
    os.kill(os.getpid(), signal.SIGTERM)  # picked up by sigwait() in _serve


def _serve(path: Path) -> int:
    # Before any thread exists: every thread inherits this mask, so a stop signal waits for
    # sigwait() below instead of landing on whichever thread happens to be running.
    signal.pthread_sigmask(signal.SIG_BLOCK, STOP_SIGNALS)
    host = PcsHost()
    # STOPPED would tell a waiting client there's nothing to wait for.
    host.set_session(Session.STARTING)
    try:
        server = ControlServer(host, path)
    except OSError as e:
        log.error("can't open the control socket %s: %s", path, e)
        return 1
    # The control socket first: clients can follow the session coming up.
    threading.Thread(target=server.serve_forever, name="control", daemon=True).start()
    log.info("serving on %s", path)
    idle = IdleStop(host, server.take_used, server.close_if_unused)
    android = Android(host, _stop_self, idle=idle.due)
    stop = threading.Event()
    threading.Thread(target=android.run, args=(stop,), name="android", daemon=True).start()
    adder = AccountAdder(host)
    threading.Thread(target=adder.run, name="accounts", daemon=True).start()
    watcher = AndroidWatcher(host, lambda: android.agent)
    threading.Thread(target=watcher.run, args=(stop,), name="watcher", daemon=True).start()

    received = signal.sigwait(STOP_SIGNALS)
    log.info("stopping (%s)", signal.Signals(received).name)
    stop.set()
    adder.stop()
    server.shutdown()  # no new clients; the socket file goes
    host.close()  # PCS's ports; anything still waiting gets Disconnected...
    if not server.drain():  # ...and that answer is sent before the process ends
        log.warning("stopped with answers still unsent")
    if android.idle:
        # We still hold the lock, so the next daemon finds the session stopped, not stopping.
        try:
            waydroid.stop_session()
        except WaydroidError as e:
            log.error("%s", e)
            return 1
    return 1 if android.failed else 0


if __name__ == "__main__":
    sys.exit(main())
