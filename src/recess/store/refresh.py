"""Keeps the store's access token fresh while it's open: a token lasts about an hour."""

import logging
import threading
from collections.abc import Callable

from PySide6.QtCore import QObject, Qt, QTimer, Signal, Slot

from recess.core.http import RequestError
from recess.core.tokens import SignInRequired, TokenProvider

log = logging.getLogger(__name__)

CHECK_INTERVAL_MS = 30_000  # short, so a token that ran out during a suspend is replaced soon
# Earlier than everyone else asks (tokens.REFRESH_MARGIN): the GUI thread finds a fresh token
# and never waits for the network.
MARGIN = 600
MAX_SKIPPED = 20  # checks skipped between attempts while Google can't be reached: 10 minutes


class TokenRefresher(QObject):
    """Gets a new token, off the GUI thread, before the current one expires, and then calls
    `on_refreshed` on the GUI thread."""

    _done = Signal(str, bool)  # the token ("" for none), worth another try

    def __init__(
        self, tokens: TokenProvider, on_refreshed: Callable[[], None], parent: QObject | None = None
    ):
        super().__init__(parent)
        self._tokens = tokens
        self._on_refreshed = on_refreshed
        self._token: str | None = None  # the one last seen
        self._busy = False
        self._failures = 0
        self._skip = 0
        self._done.connect(self._finish, Qt.ConnectionType.QueuedConnection)
        self._timer = QTimer(self)
        self._timer.setInterval(CHECK_INTERVAL_MS)
        self._timer.timeout.connect(self.check)

    def start(self) -> None:
        self._timer.start()
        self.check()

    def stop(self) -> None:
        self._timer.stop()

    @Slot()
    def check(self) -> None:
        if self._busy:
            return
        if self._skip > 0:
            self._skip -= 1
            return
        self._busy = True
        threading.Thread(target=self._refresh, name="token", daemon=True).start()

    def _refresh(self) -> None:
        token, again = "", True
        try:
            token = self._tokens.access_token(margin=MARGIN)
        except SignInRequired as e:
            log.error("%s: run `recess login`, then open the store again", e)
            again = False
        except (RequestError, ValueError, OSError) as e:
            log.warning("refreshing the access token: %s", e)
        except Exception:  # or _busy would stay set, and nothing would refresh again
            log.exception("refreshing the access token failed")
        self._done.emit(token, again)

    @Slot(str, bool)
    def _finish(self, token: str, again: bool) -> None:
        self._busy = False
        if not again:
            self.stop()
            return
        if not token:
            self._failures += 1
            self._skip = min(2**self._failures - 1, MAX_SKIPPED)
            return
        self._failures = 0
        # The first one counts too: the headers may have been built with an older token.
        if token != self._token:
            self._token = token
            self._on_refreshed()
