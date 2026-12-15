"""Handing the page's install, update, uninstall, cancel and launch requests to PCS, through the
daemon. Their outcome comes through PCS's sessions and the installed games, not the reply.
"""

import logging
import threading
from collections.abc import Callable

from PySide6.QtCore import QObject, Qt, Signal, SignalInstance, Slot

from recess.android.agent import AgentError
from recess.android.waydroid import WaydroidError
from recess.core.display import DisplaySettings
from recess.host import client, games
from recess.host.client import Client, DaemonError
from recess.host.pcs import Disconnected
from recess.host.pcs_host import UnknownMessage
from recess.proto.defs.play.games.battlestar.client.v1.proto import desktop_pb2
from recess.proto.defs.play.games.battlestar.service.v1.proto import ipc_pb2

log = logging.getLogger(__name__)

SEND_TIMEOUT = 30


def is_android(request: desktop_pb2.InstallGameRequest) -> bool:
    """An install for an Android game: platform or package type says so."""
    return (
        request.platform == desktop_pb2.PLATFORM_ANDROID
        or request.package_type == desktop_pb2.InstallGameRequest.PACKAGE_TYPE_ANDROID
    )


def install_datagram(request: desktop_pb2.InstallGameRequest, email: str) -> ipc_pb2.Datagram:
    """PCS's InstallGameRequest: the page's acquisition token, free-purchase flag and referrer,
    with the account and user 0."""
    datagram = ipc_pb2.Datagram()
    install = datagram.install_game_request
    install.package_name = request.package_name
    install.account_email = email
    install.acquisition_token = request.acquisition_token
    install.attempt_free_purchase = request.attempt_free_purchase
    install.game_install_referrer = request.game_install_referrer
    install.user_id.SetInParent()  # user 0: an empty id
    return datagram


def cancel_datagram(package: str) -> ipc_pb2.Datagram:
    datagram = ipc_pb2.Datagram()
    cancel = datagram.cancel_install_request
    cancel.package_name = package
    cancel.platform = ipc_pb2.PLATFORM_ANDROID
    cancel.user_id.SetInParent()
    return datagram


def update_datagram(package: str, email: str) -> ipc_pb2.Datagram:
    """A plain InstallGameRequest: the Play Store updates a game that's installed."""
    datagram = ipc_pb2.Datagram()
    install = datagram.install_game_request
    install.package_name = package
    install.account_email = email
    install.user_id.SetInParent()
    return datagram


def uninstall_datagram(package: str) -> ipc_pb2.Datagram:
    datagram = ipc_pb2.Datagram()
    uninstall = datagram.uninstall_game_request
    uninstall.package_name = package
    uninstall.platform = ipc_pb2.PLATFORM_ANDROID
    uninstall.user_id.SetInParent()
    return datagram


class Installer(QObject):
    """Sends each request on its own thread. When one couldn't reach PCS, calls
    `on_failed(package)` (an install or update) or `on_uninstall_failed(package)` on the GUI
    thread."""

    _failed = Signal(str)
    _uninstall_failed = Signal(str)
    _launched = Signal(str, bool)

    def __init__(
        self,
        on_failed: Callable[[str], None],
        connect: Callable[[], Client] = lambda: client.connect(start=False),
        parent: QObject | None = None,
        on_launched: Callable[[str, bool], None] = lambda package, ok: None,
        on_uninstall_failed: Callable[[str], None] = lambda package: None,
    ):
        super().__init__(parent)
        self._on_failed = on_failed
        self._on_launched = on_launched
        self._on_uninstall_failed = on_uninstall_failed
        self._connect = connect
        self._failed.connect(self._deliver, Qt.ConnectionType.QueuedConnection)
        self._uninstall_failed.connect(
            self._deliver_uninstall_failed, Qt.ConnectionType.QueuedConnection
        )
        self._launched.connect(self._deliver_launched, Qt.ConnectionType.QueuedConnection)

    def launch(self, package: str, display: DisplaySettings | None = None) -> threading.Thread:
        """Start the game on a thread, at `display`'s size if given; `on_launched(package,
        started)` on the GUI thread when the attempt is over."""
        thread = threading.Thread(
            target=self._launch, args=(package, display), name=f"launch-{package}", daemon=True
        )
        thread.start()
        return thread

    def _launch(self, package: str, display: DisplaySettings | None) -> None:
        started = False
        try:
            started = games.launch(package, self._connect, display=display)
        except (Disconnected, UnknownMessage, DaemonError, AgentError, WaydroidError, OSError) as e:
            log.error("%s: couldn't launch: %s", package, e)
        finally:
            self._launched.emit(package, started)

    @Slot(str, bool)
    def _deliver_launched(self, package: str, started: bool) -> None:
        self._on_launched(package, started)

    def install(self, request: desktop_pb2.InstallGameRequest, email: str) -> threading.Thread:
        log.info(
            "%s: asking Android to install it%s",
            request.package_name,
            " (with the store's acquisition token)" if request.acquisition_token else "",
        )
        return self._start(request.package_name, install_datagram(request, email), self._failed)

    def cancel(self, package: str) -> threading.Thread:
        log.info("%s: asking Android to cancel its install", package)
        return self._start(package, cancel_datagram(package))

    def uninstall(self, package: str) -> threading.Thread:
        log.info("%s: asking Android to uninstall it", package)
        return self._start(package, uninstall_datagram(package), self._uninstall_failed)

    def update(self, package: str, email: str, running: bool) -> threading.Thread:
        """Update the game, closing it first if it's running."""
        log.info("%s: asking Android to update it", package)
        datagram = update_datagram(package, email)
        return self._start(package, datagram, self._failed, close_first=running)

    def _start(
        self,
        package: str,
        datagram: ipc_pb2.Datagram,
        failed: SignalInstance | None = None,
        close_first: bool = False,
    ) -> threading.Thread:
        thread = threading.Thread(
            target=self._send,
            args=(package, datagram, failed, close_first),
            name=f"pcs-{package}",
            daemon=True,
        )
        thread.start()
        return thread

    def _send(
        self,
        package: str,
        datagram: ipc_pb2.Datagram,
        failed: SignalInstance | None,
        close_first: bool,
    ) -> None:
        kind = datagram.WhichOneof("request_body")
        try:
            if close_first and not games.stop(package, self._connect):
                log.warning("%s: still running: updating it all the same", package)
            with self._connect() as conn:
                conn.request(datagram, SEND_TIMEOUT)
        except TimeoutError as e:
            # PCS may still act on it: its sessions will tell.
            log.warning("%s: %s: %s", package, kind, e)
        except (Disconnected, UnknownMessage, DaemonError, AgentError, WaydroidError, OSError) as e:
            log.error("%s: %s didn't reach Android: %s", package, kind, e)
            if failed is not None:
                failed.emit(package)

    @Slot(str)
    def _deliver_uninstall_failed(self, package: str) -> None:
        self._on_uninstall_failed(package)

    @Slot(str)
    def _deliver(self, package: str) -> None:
        self._on_failed(package)
