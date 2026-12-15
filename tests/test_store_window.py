"""The store window: the page loads only when told to, once, and the window
shows when the page has loaded, not before (a blank white view otherwise). A local page
stands in for the store, so no network is needed."""

import time

import pytest
from PySide6.QtCore import QByteArray, QCoreApplication, QEvent, QObject, QUrl
from PySide6.QtWebEngineCore import QWebEngineUrlRequestInfo

from recess import constants
from recess.store.window import Interceptor, StoreWindow

TIMEOUT = 10


def pump_until(predicate) -> bool:
    deadline = time.monotonic() + TIMEOUT
    while time.monotonic() < deadline:
        QCoreApplication.processEvents()
        if predicate():
            return True
        time.sleep(0.01)
    return False


@pytest.fixture
def make_window(qapp, tmp_path, monkeypatch):
    made = []
    owner = QObject()  # the profile's parent: released after the windows, not at exit

    def make(url: str) -> StoreWindow:
        monkeypatch.setattr(constants, "STORE_URL", url)
        w = StoreWindow(
            headers=[],
            lang="en",
            data_dir=tmp_path,
            profile_parent=owner,
            initial=list,
            on_request=lambda r: None,
        )
        made.append(w)
        return w

    yield make
    for w in made:
        w.close()
        w.deleteLater()
    # Deferred deletes need an explicit flush outside an event loop: the windows (and their
    # pages) first, then the profile's owner.
    QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)
    owner.deleteLater()
    QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)


def page_url(tmp_path, body="<p>store</p>") -> str:
    page = tmp_path / "store.html"
    page.write_text(f"<!doctype html><html><body>{body}</body></html>")
    return page.as_uri()


def test_nothing_loads_or_shows_until_asked(make_window, tmp_path):
    w = make_window(page_url(tmp_path))
    QCoreApplication.processEvents()
    assert not w.isVisible()
    assert w.url().isEmpty()


def test_the_window_shows_once_the_page_has_loaded(make_window, tmp_path):
    w = make_window(page_url(tmp_path))
    finished = []
    w.loadFinished.connect(lambda ok: finished.append((ok, w.isVisible())))
    w.load_store()
    assert not w.isVisible()  # loading: not yet
    assert pump_until(lambda: finished)
    assert w.isVisible()
    assert w.url().toString() == constants.STORE_URL


def test_a_failed_load_still_shows_the_window(make_window, tmp_path):
    w = make_window((tmp_path / "missing.html").as_uri())
    w.load_store()
    assert pump_until(w.isVisible)


def test_the_page_loads_once(make_window, tmp_path):
    w = make_window(page_url(tmp_path))
    starts = []
    w.loadStarted.connect(lambda: starts.append(1))
    w.load_store()
    w.load_store()
    assert pump_until(w.isVisible)
    w.load_store()
    QCoreApplication.processEvents()
    assert starts == [1]


class FakeRequest:
    """What the interceptor sees of one request."""

    def __init__(self, url: str):
        self._url = QUrl(url)
        self.headers: list[tuple[bytes, bytes]] = []
        self.redirected = False

    def requestUrl(self):
        return self._url

    def resourceType(self):
        return QWebEngineUrlRequestInfo.ResourceType.ResourceTypeMainFrame

    def requestMethod(self):
        return QByteArray(b"GET")

    def setHttpHeader(self, name, value):
        self.headers.append((name, value))

    def redirect(self, url):
        self.redirected = True


@pytest.mark.parametrize(
    "url, sent",
    [
        ("https://play.google.com/googleplaygamesfe/", True),
        ("http://play.google.com/googleplaygamesfe/", False),
        ("https://example.com/", False),
    ],
)
def test_the_token_only_goes_to_google_over_https(qapp, url, sent):
    token = [(b"authorization", b"Bearer x")]
    request = FakeRequest(url)
    Interceptor(token, "en").interceptRequest(request)  # type: ignore[arg-type]
    assert request.headers == (token if sent else [])
    assert request.redirected == sent
