"""The store's feed of Android's state: connects to the daemon, starting it (and so Android)
when it isn't running, and hands every state to the GUI thread.
"""

import logging
import threading
from collections.abc import Callable, Iterator

from PySide6.QtCore import QObject, Qt, Signal, Slot

from recess.host import client
from recess.host.client import Client, DaemonError
from recess.host.pcs_host import AndroidState

log = logging.getLogger(__name__)

RETRY_MIN = 2
RETRY_MAX = 60
# What the store believes while it can't hear the daemon: nothing is running.
UNKNOWN = AndroidState(connected=False, user=None, pcs=None)


class AndroidFeed(QObject):
    """Calls `on_state` on the GUI thread with each of the daemon's states. While the daemon
    can't be reached it reports UNKNOWN and keeps trying, starting it: an open store keeps
    Android running."""

    _state = Signal(object)

    def __init__(
        self,
        on_state: Callable[[AndroidState], None],
        connect: Callable[[], Client] = client.connect,
        parent: QObject | None = None,
    ):
        super().__init__(parent)
        self._on_state = on_state
        self._connect = connect
        self._stopped = threading.Event()
        self._lock = threading.Lock()
        self._client: Client | None = None
        self._thread: threading.Thread | None = None
        self._state.connect(self._deliver, Qt.ConnectionType.QueuedConnection)

    def start(self) -> None:
        self._thread = threading.Thread(target=self._run, name="android-feed", daemon=True)
        self._thread.start()

    def stop(self, timeout: float = 5) -> None:
        self._stopped.set()
        with self._lock:
            if self._client is not None:
                self._client.interrupt()
        if self._thread is not None:
            self._thread.join(timeout)

    @Slot(object)
    def _deliver(self, state: AndroidState) -> None:
        if not self._stopped.is_set():
            self._on_state(state)

    def _run(self) -> None:
        delay = RETRY_MIN
        while not self._stopped.is_set():
            heard = False
            try:
                for state in self._follow():
                    heard = True
                    self._state.emit(state)
            except (DaemonError, OSError) as e:
                if self._stopped.is_set():
                    return
                if heard:  # it was up, and went: the next one should be quick to start too
                    delay = RETRY_MIN
                log.warning("Android's state: %s; trying again in %s s", e, delay)
            self._state.emit(UNKNOWN)
            if self._stopped.wait(delay):
                return
            delay = min(delay * 2, RETRY_MAX)

    def _follow(self) -> Iterator[AndroidState]:
        conn = self._connect()
        with self._lock:
            if self._stopped.is_set():
                conn.close()
                return
            self._client = conn
        try:
            yield from conn.subscribe()
        finally:
            with self._lock:
                self._client = None
            conn.close()
