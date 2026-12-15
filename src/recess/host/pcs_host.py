"""PCS's protocol on top of its connections: requests matched to their replies, Android's
state as PCS reports it, and the Waydroid session's phase as the daemon reports it.
"""

import itertools
import logging
import threading
from collections.abc import Callable
from dataclasses import dataclass, replace
from enum import StrEnum

from google.protobuf.message import Message

from recess.host.pcs import Disconnected, PcsLink
from recess.proto.defs.play.games.battlestar.service.v1.proto import ipc_pb2

log = logging.getLogger(__name__)


class Session(StrEnum):
    """The Waydroid session, as the daemon sees it while bringing Android up."""

    STOPPED = "stopped"  # not running, and nobody is starting it
    STARTING = "starting"  # being started (or thawed): Android isn't usable yet
    RUNNING = "running"  # up; PCS connects once Android has booted
    FAILED = "failed"  # couldn't be brought up: see AndroidState.error


@dataclass(frozen=True)
class InstalledApp:
    """A game Android has installed."""

    package: str
    version_code: int
    installed_ms: int = 0  # first install, ms since the epoch; 0: not known


@dataclass(frozen=True)
class AndroidState:
    """What PCS last reported, as one snapshot. None: not reported yet, or PCS isn't there."""

    connected: bool
    user: ipc_pb2.AndroidUserState | None
    pcs: ipc_pb2.PlayClientServiceState | None
    session: Session = Session.STOPPED
    error: str | None = None  # why the session is FAILED
    boot: int = 0  # Android's own boot, in percent
    # Android runs ARM code; None until read from the running Android.
    arm_translation: bool | None = None
    # The installed games, as our service in Android reports them; None until read.
    apps: tuple[InstalledApp, ...] | None = None
    # Installed games with a live process; None until read.
    running: tuple[str, ...] | None = None

    @property
    def device_id(self) -> str | None:
        """The Play Store's device id, in decimal as the store wants it. None until known."""
        if self.user is None or not self.user.phonesky_readiness_state.device_id:
            return None
        return str(self.user.phonesky_readiness_state.device_id)


class RequestError(Exception):
    """PCS didn't give a usable answer."""


class UnknownMessage(RequestError):
    """PCS doesn't understand this request (it replied UnknownMessageResponse)."""


class _Pending:
    """One request's replies, filled in by the reader thread."""

    def __init__(self):
        self.replies: list[ipc_pb2.Datagram] = []
        self.error: Exception | None = None
        self.done = threading.Event()

    def fail(self, error: Exception) -> None:
        self.error = error
        self.done.set()


type Subscriber = Callable[[AndroidState], None]


class PcsHost:
    """PCS's connections, with requests and their replies matched up."""

    def __init__(self, address: str | None = None):
        """`address`: where to listen for PCS; by default Waydroid's bridge, looked up when
        start() binds (the bridge only exists while the session runs)."""
        self._address = address
        self._lock = threading.Lock()
        self._ids = itertools.count(1)
        self._pending: dict[str, _Pending] = {}
        self._user_state: ipc_pb2.AndroidUserState | None = None
        self._pcs_state: ipc_pb2.PlayClientServiceState | None = None
        self._subscribers: list[Subscriber] = []
        # One notification at a time, so a subscriber never gets an older state after a newer one.
        self._notify_lock = threading.RLock()
        self._session = Session.STOPPED
        self._error: str | None = None
        self._boot = 0
        self._arm_translation: bool | None = None
        self._apps: tuple[InstalledApp, ...] | None = None
        self._running: tuple[str, ...] | None = None
        self.link: PcsLink | None = None

    def start(self) -> None:
        """Listen for PCS. OSError if the address can't be bound (no bridge: no session)."""
        link = PcsLink(self._address, on_datagram=self._dispatch, on_disconnect=self._lost_pcs)
        link.start()
        self.link = link

    def close(self) -> None:
        if self.link is not None:
            self.link.close()  # fails anything still waiting, through on_disconnect

    @property
    def connected(self) -> bool:
        return self.link is not None and self.link.connected

    def set_session(self, session: Session, error: str | None = None) -> None:
        """The daemon's view of the Waydroid session. Subscribers hear of a change."""
        with self._lock:
            # Boot progress belongs to one run: it starts again with the next.
            boot = self._boot if session == Session.RUNNING else 0
            if (self._session, self._error, self._boot) == (session, error, boot):
                return
            self._session, self._error, self._boot = session, error, boot
        self._notify()

    def set_boot(self, percent: int) -> None:
        """How far Android's boot has got. It only rises: a lower value is ignored."""
        with self._lock:
            if percent <= self._boot:
                return
            self._boot = percent
        self._notify()

    def set_arm_translation(self, supported: bool) -> None:
        """Whether this Android runs ARM code, once read from it."""
        with self._lock:
            if self._arm_translation == supported:
                return
            self._arm_translation = supported
        self._notify()

    def set_apps(
        self, apps: tuple[InstalledApp, ...], running: tuple[str, ...] | None = None
    ) -> None:
        """The installed games, and those running, as last read from Android."""
        with self._lock:
            if self._apps == apps and (running is None or self._running == running):
                return
            self._apps = apps
            if running is not None:
                self._running = running
        self._notify()

    def state(self) -> AndroidState:
        """A snapshot: copies, so nothing a caller does reaches what the reader thread holds."""
        with self._lock:
            user, pcs_state = self._user_state, self._pcs_state
            session, error, boot = self._session, self._error, self._boot
            arm_translation, apps, running = self._arm_translation, self._apps, self._running
        return AndroidState(
            connected=self.connected,
            user=_copy(user),
            pcs=_copy(pcs_state),
            session=session,
            error=error,
            boot=boot,
            arm_translation=arm_translation,
            apps=apps,
            running=running,
        )

    def subscribe(self, callback: Subscriber) -> Callable[[], None]:
        """Call `callback` with a new snapshot after every change. Returns the unsubscribe.

        Callbacks must be quick, and must not make requests: they may run on the thread that
        reads PCS's replies.
        """
        with self._lock:
            self._subscribers.append(callback)

        def unsubscribe() -> None:
            with self._lock:
                if callback in self._subscribers:
                    self._subscribers.remove(callback)

        return unsubscribe

    def request(self, datagram: ipc_pb2.Datagram, timeout: float = 30) -> list[ipc_pb2.Datagram]:
        """Send `datagram` with a fresh id; return PCS's replies, the terminal one last.

        Raises UnknownMessage if PCS doesn't understand it, Disconnected if PCS isn't there or
        goes away meanwhile, TimeoutError if no terminal reply comes within `timeout` seconds.
        """
        pending = _Pending()
        with self._lock:
            request_id = str(next(self._ids))
            # Registered before sending: a quick reply mustn't find nobody waiting.
            self._pending[request_id] = pending
        out = ipc_pb2.Datagram()
        out.CopyFrom(datagram)  # the caller's message stays as it was
        out.request_id = request_id
        try:
            if self.link is None:
                raise Disconnected("PCS isn't connected")
            self.link.send(out)
            if not pending.done.wait(timeout):
                raise TimeoutError(f"no reply from PCS to request {request_id} in {timeout} s")
            if pending.error is not None:
                raise pending.error
            return pending.replies
        finally:
            with self._lock:
                self._pending.pop(request_id, None)

    def _dispatch(self, datagram: ipc_pb2.Datagram) -> None:
        """Runs on the reader thread: replies go to their waiter, the rest is PCS's own."""
        if not datagram.response_to:
            self._from_pcs(datagram)
            return

        with self._lock:
            pending = self._pending.get(datagram.response_to)
        if pending is None:  # timed out already, or not ours
            log.debug("reply to unknown request: %s", datagram.response_to)
            return

        if datagram.WhichOneof("response_body") == "unknown_message_response":
            pending.fail(UnknownMessage(f"PCS doesn't understand request {datagram.response_to}"))
            return

        pending.replies.append(datagram)
        if datagram.terminal_response:
            pending.done.set()

    def _from_pcs(self, datagram: ipc_pb2.Datagram) -> None:
        """PCS's own messages: keep the state, ignore telemetry."""
        body = datagram.WhichOneof("request_body")
        match body:
            case "user_state":
                if datagram.user_state.user_id.id != 0:  # only user 0; user 0 is an empty id
                    return
                with self._lock:
                    self._user_state = _copy(datagram.user_state)
            case "pcs_state":
                with self._lock:
                    self._pcs_state = _copy(datagram.pcs_state)
            case "guest_log_events_request":  # telemetry: deliberately ignored
                return
            case _:
                log.debug("from PCS, not handled: %s", body)
                return
        self._notify()

    def _notify(self) -> None:
        with self._notify_lock:
            snapshot = self.state()
            with self._lock:
                subscribers = list(self._subscribers)
            for callback in subscribers:
                own = replace(snapshot, user=_copy(snapshot.user), pcs=_copy(snapshot.pcs))
                try:
                    callback(own)
                except Exception:
                    log.exception("state subscriber failed")

    def _lost_pcs(self) -> None:
        """PCS went away: its state is no longer true, and no reply is coming."""
        with self._lock:
            self._user_state = self._pcs_state = None
            waiting = list(self._pending.values())
        for pending in waiting:
            pending.fail(Disconnected("PCS disconnected before replying"))
        self._notify()


def _copy[M: Message](message: M | None) -> M | None:
    if message is None:
        return None
    out = type(message)()
    out.CopyFrom(message)
    return out
