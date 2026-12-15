"""What the page's JavaScript sees of the engine: Chrome 117 on Windows, as with CEF in the
official client.

Uses make_profile, the real profile setup, with a temporary data directory, on offscreen pages.
"""

import pytest
from PySide6.QtCore import QUrl
from PySide6.QtWebEngineCore import QWebEngineScript

from recess import constants
from recess.store.window import (
    Interceptor,
    make_profile,
    navigator_script,
    navigator_ua,
)
from tests.webpage import WebPage

STORE = QUrl(constants.STORE_URL)
MAJOR = constants.STORE_CHROME_FULL_VERSION.split(".")[0]
BRANDS = [{"brand": b, "version": v.split(".")[0]} for b, v in constants.STORE_CLIENT_HINT_BRANDS]
FULL_BRANDS = [{"brand": b, "version": v} for b, v in constants.STORE_CLIENT_HINT_BRANDS]
LOW_ENTROPY = {"brands": BRANDS, "mobile": False, "platform": "Windows"}


@pytest.fixture
def web(qapp, tmp_path):
    profile = make_profile(tmp_path, Interceptor([], "en"), qapp)
    page = WebPage(profile)
    page.load("", STORE)
    yield page
    page.close()


# --- The script --------------------------------------------------------------------


def test_script_settings():
    script = navigator_script()
    assert script.injectionPoint() == QWebEngineScript.InjectionPoint.DocumentCreation
    assert script.worldId() == QWebEngineScript.ScriptWorldId.MainWorld
    assert script.runsOnSubFrames()


def test_ua_values_come_from_constants():
    assert navigator_ua() == {
        "brands": BRANDS,
        "fullVersionList": FULL_BRANDS,
        "uaFullVersion": constants.STORE_CHROME_FULL_VERSION,
        "platformVersion": constants.STORE_PLATFORM_VERSION,
    }
    assert {"brand": "Chromium", "version": "117"} in navigator_ua()["brands"]


def test_profile_has_the_script(qapp, tmp_path):
    profile = make_profile(tmp_path, Interceptor([], "en"), qapp)
    assert profile.scripts().find("recess-navigator")
    profile.deleteLater()


# --- Top frame ---------------------------------------------------------------------


def test_platform_is_win32(web):
    assert web.js("navigator.platform") == "Win32"


def test_user_agent_matches_headers(web):
    assert web.js("navigator.userAgent") == constants.STORE_USER_AGENT


def test_low_entropy_values(web):
    assert web.js("navigator.userAgentData.brands") == BRANDS
    assert web.js("navigator.userAgentData.mobile") is False
    assert web.js("navigator.userAgentData.platform") == "Windows"


def test_to_json_is_low_entropy(web):
    assert web.js("JSON.parse(JSON.stringify(navigator.userAgentData))") == LOW_ENTROPY


def test_no_real_engine_leaks(web):
    text = web.js("JSON.stringify(navigator.userAgentData) + navigator.platform")
    assert "Linux" not in text
    assert "140" not in text


@pytest.mark.parametrize(
    ("hint", "value"),
    [
        ("architecture", "x86"),
        ("bitness", "64"),
        ("model", ""),
        ("wow64", False),
        ("platformVersion", constants.STORE_PLATFORM_VERSION),
        ("uaFullVersion", constants.STORE_CHROME_FULL_VERSION),
        ("fullVersionList", FULL_BRANDS),
    ],
)
def test_high_entropy_hint(web, hint, value):
    values = web.js_await(f"navigator.userAgentData.getHighEntropyValues([{hint!r}])")
    assert values == {**LOW_ENTROPY, hint: value}


def test_high_entropy_only_what_was_asked(web):
    values = web.js_await("navigator.userAgentData.getHighEntropyValues(['bitness', 'nonsense'])")
    assert values == {**LOW_ENTROPY, "bitness": "64"}


def test_high_entropy_returns_a_promise(web):
    assert web.js("navigator.userAgentData.getHighEntropyValues([]) instanceof Promise") is True


def test_user_agent_data_is_the_same_object(web):
    assert web.js("navigator.userAgentData === navigator.userAgentData") is True


def test_returned_brands_are_copies(web):
    web.js(
        "(navigator.userAgentData.brands[0].version = 'x', navigator.userAgentData.brands.pop(), 0)"
    )
    assert web.js("navigator.userAgentData.brands") == BRANDS


def test_overrides_live_on_the_prototype(web):
    descriptor = (
        "(() => { const d = Object.getOwnPropertyDescriptor(Navigator.prototype, %r);"
        " return [typeof d.get, d.configurable, d.enumerable]; })()"
    )
    for name in ("platform", "userAgentData"):
        assert web.js(descriptor % name) == ["function", True, True]
    assert web.js("Object.getOwnPropertyNames(navigator)") == []


def test_ua_is_not_a_page_global(web):
    assert web.js("typeof UA") == "undefined"


def test_page_can_declare_its_own_ua(web):
    # A top-level `const UA` from the injected script would make this a SyntaxError.
    web.load("<script>let UA = 'page'; window.ok = UA;</script>", STORE)
    assert web.js("window.ok") == "page"
    assert web.js("navigator.platform") == "Win32"


def test_applies_before_page_scripts(web):
    web.load("<script>window.early = navigator.platform;</script>", STORE)
    assert web.js("window.early") == "Win32"


# --- Every frame and page ----------------------------------------------------------


@pytest.mark.parametrize("frame", ['srcdoc="<p>x"', 'src="about:blank"'])
def test_subframes_see_the_same(web, frame):
    web.load(f"<iframe id=f {frame}></iframe>", STORE)
    web.wait_for("document.getElementById('f').contentDocument?.readyState === 'complete'")
    child = "document.getElementById('f').contentWindow.navigator"
    assert web.js(f"{child}.platform") == "Win32"
    assert web.js(f"{child}.userAgentData.brands") == BRANDS


def test_other_origins_see_the_same(web):
    # Profile-wide: popups and non-store pages (accounts.google.com, payments) too.
    web.load("", QUrl("https://accounts.google.com/"))
    assert web.js("navigator.platform") == "Win32"
