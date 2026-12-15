"""An offscreen QtWebEngine page for tests: load local HTML, evaluate JS, wait.

Pages are local HTML given a base URL, so nothing touches the network.
"""

import json
import time

import pytest
from PySide6.QtCore import QEventLoop, QTimer, QUrl
from PySide6.QtWebEngineCore import QWebEnginePage, QWebEngineProfile

TIMEOUT = 10.0


class WebPage:
    def __init__(self, profile: QWebEngineProfile):
        self.profile = profile
        self.page = QWebEnginePage(profile)

    def load(self, body: str, base: QUrl) -> None:
        loop = QEventLoop()
        ok = []
        self.page.loadFinished.connect(lambda r: (ok.append(r), loop.quit()))
        self.page.setHtml(f"<!doctype html><html><body>{body}</body></html>", base)
        QTimer.singleShot(int(TIMEOUT * 1000), loop.quit)
        loop.exec()
        self.page.loadFinished.disconnect()
        assert ok == [True], "page did not load"

    def js(self, code: str):
        """Evaluate a JS expression in the main world and return its value.

        The value goes through JSON: PySide can't convert JS arrays from runJavaScript.
        """
        loop = QEventLoop()
        out = []
        wrapped = f"JSON.stringify(({code}) ?? null)"
        self.page.runJavaScript(wrapped, 0, lambda r: (out.append(r), loop.quit()))
        QTimer.singleShot(int(TIMEOUT * 1000), loop.quit)
        loop.exec()
        assert out, f"no result from {code!r}"
        return json.loads(out[0])

    def js_await(self, code: str):
        """Like js, for an expression that gives a promise: runJavaScript doesn't wait for one."""
        self.js(
            "(window.__pgResult = undefined,"
            f" Promise.resolve({code}).then("
            " (v) => { window.__pgResult = JSON.stringify({ v: v ?? null }); },"
            " (e) => { window.__pgResult = JSON.stringify({ error: String(e) }); }),"
            " 0)"
        )
        result = json.loads(self.wait_for("window.__pgResult"))
        assert "error" not in result, result.get("error")
        return result["v"]

    def wait_for(self, code: str):
        """Poll a JS expression until it's truthy, and return it."""
        deadline = time.monotonic() + TIMEOUT
        while time.monotonic() < deadline:
            value = self.js(code)
            if value:
                return value
            self.spin(0.05)
        pytest.fail(f"timed out waiting for {code!r}")

    def close(self) -> None:
        # The page must go before its profile, or QtWebEngine warns about the release order.
        self.page.deleteLater()
        self.spin(0.05)
        self.profile.deleteLater()

    @staticmethod
    def spin(seconds: float) -> None:
        loop = QEventLoop()
        QTimer.singleShot(int(seconds * 1000), loop.quit)
        loop.exec()
