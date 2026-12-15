"""The Python end of the store page's bridge (bridge.js): its requests in, our updates out."""

import json
import logging
from collections.abc import Callable

from PySide6.QtCore import QObject, QUrl, Signal, Slot

from recess import constants
from recess.proto import from_jspb, to_jspb
from recess.proto.defs.play.games.battlestar.client.v1.proto.desktop_pb2 import (
    DesktopRequest,
)
from recess.proto.defs.play.games.battlestar.client.v1.proto.web_pb2 import (
    WebRequest,
)

_STORE = QUrl(constants.STORE_URL)

# onFailure codes for failed requests.
DECODE_FAILURE = 1
EMPTY_REQUEST = 2

log = logging.getLogger(__name__)


class Bridge(QObject):
    reply = Signal(int, bool, int, str)

    def __init__(
        self,
        page_url: Callable[[], QUrl],
        initial: Callable[[], list[WebRequest]],
        on_request: Callable[[DesktopRequest], None],
        parent: QObject | None = None,
    ) -> None:
        super().__init__(parent)
        self._page_url = page_url
        self._initial = initial
        self._on_request = on_request
        self._handlers: set[int] = set()

    @Slot(str, int, str, bool)
    def query(self, kind: str, query_id: int, request: str, persistent: bool) -> None:
        url = self._page_url()
        if url.scheme() != _STORE.scheme() or url.host() != _STORE.host():
            log.warning("ignoring %s from %s", kind, url.toString())
            return

        match kind:
            case "v1Query":
                try:
                    msg = from_jspb(json.loads(request), DesktopRequest)
                except ValueError as e:
                    self._fail(query_id, DECODE_FAILURE, str(e))
                    return

                query = msg.WhichOneof("request")
                if query is None:
                    self._fail(query_id, EMPTY_REQUEST, "no request set")
                    return

                log.info("got query %s", query)
                self._ok(query_id)
                try:
                    self._on_request(msg)
                except Exception:
                    log.exception("handling %s failed", query)
            case "registerV1WebRequestHandler":
                self._handlers.add(query_id)
                for r in self._initial():
                    self._send(query_id, r)
            case "v1QueryCancel":
                log.debug("cancelling query %i", query_id)
            case "registerV1WebRequestHandlerCancel":
                self._handlers.discard(query_id)
            case _:
                log.warning("unhandled query kind: %s", kind)

    def push(self, request: WebRequest) -> None:
        if not self._handlers:
            log.debug(
                "dropping %s push: no registered handlers",
                request.WhichOneof("request"),
            )
            return

        for h in list(self._handlers):
            self._send(h, request)

    def reset(self) -> None:
        self._handlers.clear()

    def _ok(self, query_id: int, payload: str = "") -> None:
        self.reply.emit(query_id, True, 0, payload)

    def _fail(self, query_id: int, code: int, message: str) -> None:
        self.reply.emit(query_id, False, code, message)

    def _send(self, handler_id: int, request: WebRequest) -> None:
        payload = json.dumps(to_jspb(request), separators=(",", ":"))
        self._ok(handler_id, payload)
