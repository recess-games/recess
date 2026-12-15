"""The store window: QtWebEngine with our profile, request headers and page scripts."""

import json
from collections.abc import Callable
from importlib.resources import files
from pathlib import Path

from PySide6.QtCore import QFile, QIODevice, QObject, QUrl
from PySide6.QtWebChannel import QWebChannel
from PySide6.QtWebEngineCore import (
    QWebEnginePage,
    QWebEngineProfile,
    QWebEngineProfileBuilder,
    QWebEngineScript,
    QWebEngineUrlRequestInfo,
    QWebEngineUrlRequestInterceptor,
)
from PySide6.QtWebEngineWidgets import QWebEngineView

from recess import constants
from recess.proto.defs.play.games.battlestar.client.v1.proto.desktop_pb2 import (
    DesktopRequest,
)
from recess.proto.defs.play.games.battlestar.client.v1.proto.web_pb2 import (
    WebRequest,
)
from recess.store.bridge import Bridge
from recess.store.headers import is_token_host, should_add_hl, with_hl


class Interceptor(QWebEngineUrlRequestInterceptor):
    def __init__(
        self,
        headers: list[tuple[bytes, bytes]],
        lang: str,
        parent: QObject | None = None,
    ):
        super().__init__(parent)
        self._headers = headers
        self._lang = lang

    def interceptRequest(self, info: QWebEngineUrlRequestInfo) -> None:
        url = info.requestUrl()
        if url.scheme() != "https" or not is_token_host(url.host()):
            return  # the token never goes out unencrypted
        for name, value in self._headers:
            info.setHttpHeader(name, value)
        main = info.resourceType() == QWebEngineUrlRequestInfo.ResourceType.ResourceTypeMainFrame
        if should_add_hl(url.host(), main, info.requestMethod().toStdString()):
            new = with_hl(url.toString(), self._lang)
            if new is not None:
                info.redirect(QUrl(new))

    def set_headers(self, headers: list[tuple[bytes, bytes]]) -> None:
        self._headers = headers


def make_profile(
    data_dir: Path, interceptor: Interceptor, parent: QObject, lang: str = "en"
) -> QWebEngineProfile:
    builder = QWebEngineProfileBuilder()
    builder.setPersistentStoragePath(str(data_dir / "web"))
    builder.setCachePath(str(data_dir / "web-cache"))

    profile = builder.createProfile("recess", parent)
    profile.setHttpUserAgent(constants.STORE_USER_AGENT)
    profile.setHttpAcceptLanguage(lang)
    hints = profile.clientHints()
    hints.setFullVersionList(dict(constants.STORE_CLIENT_HINT_BRANDS))
    hints.setFullVersion(constants.STORE_CHROME_FULL_VERSION)
    hints.setPlatform("Windows")
    hints.setAllClientHintsEnabled(False)
    profile.scripts().insert(navigator_script())
    profile.setUrlRequestInterceptor(interceptor)
    return profile


def navigator_ua() -> dict:
    """The values navigator.js reports, from the constants (the UA declared in navigator.d.ts)."""
    brands = constants.STORE_CLIENT_HINT_BRANDS
    return {
        "brands": [{"brand": b, "version": v.split(".")[0]} for b, v in brands],
        "fullVersionList": [{"brand": b, "version": v} for b, v in brands],
        "uaFullVersion": constants.STORE_CHROME_FULL_VERSION,
        "platformVersion": constants.STORE_PLATFORM_VERSION,
    }


def navigator_script() -> QWebEngineScript:
    js = files("recess.store").joinpath("navigator.js").read_text(encoding="utf-8")
    # A block, not a top-level const: UA must not become a global the page could collide with.
    source = "{\nconst UA = " + json.dumps(navigator_ua()) + ";\n" + js + "\n}"

    script = QWebEngineScript()
    script.setName("recess-navigator")
    script.setSourceCode(source)
    script.setInjectionPoint(QWebEngineScript.InjectionPoint.DocumentCreation)
    script.setWorldId(QWebEngineScript.ScriptWorldId.MainWorld)
    script.setRunsOnSubFrames(True)
    return script


def bridge_script() -> QWebEngineScript:
    """qwebchannel.js plus the bridge shim, injected into the top frame before page scripts."""
    f = QFile(":/qtwebchannel/qwebchannel.js")
    if not f.open(QIODevice.OpenModeFlag.ReadOnly):
        raise RuntimeError("qwebchannel.js isn't available in this Qt build")
    qwebchannel = bytes(f.readAll().data()).decode()

    shim = files("recess.store").joinpath("bridge.js").read_text(encoding="utf-8")

    script = QWebEngineScript()
    script.setName("recess-bridge")
    script.setSourceCode(qwebchannel + "\n" + shim)
    script.setInjectionPoint(QWebEngineScript.InjectionPoint.DocumentCreation)
    script.setWorldId(QWebEngineScript.ScriptWorldId.MainWorld)
    script.setRunsOnSubFrames(False)
    return script


def attach_bridge(
    page: QWebEnginePage,
    initial: Callable[[], list[WebRequest]],
    on_request: Callable[[DesktopRequest], None],
) -> Bridge:
    """Give page the store bridge. Call before loading."""
    bridge = Bridge(
        page_url=page.url,
        initial=initial,
        on_request=on_request,
        parent=page,
    )
    channel = QWebChannel(page)
    channel.registerObject("bridge", bridge)
    page.setWebChannel(channel)
    page.scripts().insert(bridge_script())
    # A new document means new shim state, with ids starting at 1 again.
    page.loadStarted.connect(bridge.reset)
    return bridge


class StoreWindow(QWebEngineView):
    def __init__(
        self,
        headers: list[tuple[bytes, bytes]],
        lang: str,
        data_dir: Path,
        profile_parent: QObject,
        initial: Callable[[], list[WebRequest]],
        on_request: Callable[[DesktopRequest], None],
    ):
        super().__init__()
        self._interceptor = Interceptor(headers, lang, self)
        self._profile = make_profile(data_dir, self._interceptor, profile_parent, lang)
        self._page = QWebEnginePage(self._profile, self)

        self._bridge = attach_bridge(self._page, initial, on_request)

        self.setPage(self._page)
        self.setWindowTitle("Google Play Games")
        self.resize(1280, 800)
        self._loaded = False
        # Shown once the page has loaded or failed: until then it's a blank white view.
        self.loadFinished.connect(self._reveal)

    def load_store(self) -> None:
        """Load the store page, once. Held back until Waydroid's network has settled: Chromium
        aborts loads in flight when the host's network changes."""
        if self._loaded:
            return
        self._loaded = True
        self.load(QUrl(constants.STORE_URL))

    def _reveal(self, ok: bool) -> None:
        if not self.isVisible():
            self.show()

    def push(self, request: WebRequest) -> None:
        self._bridge.push(request)

    def set_headers(self, headers: list[tuple[bytes, bytes]]) -> None:
        self._interceptor.set_headers(headers)
