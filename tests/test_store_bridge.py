"""The bridge end to end: the injected shim in a real QtWebEngine page, talking to Bridge.

Uses attach_bridge, the same wiring StoreWindow uses, on an offscreen page. Pages are local HTML
given the store's URL as their base, so nothing touches the network and the host check passes.
"""

import json

import pytest
from PySide6.QtCore import QUrl
from PySide6.QtWebEngineCore import QWebEngineProfile, QWebEngineScript

from recess import constants
from recess.proto import to_jspb
from recess.proto.defs.play.games.battlestar.client.v1.proto import (
    desktop_pb2,
    web_pb2,
)
from recess.store.bridge import DECODE_FAILURE
from recess.store.window import attach_bridge, bridge_script
from tests.webpage import WebPage

STORE = QUrl(constants.STORE_URL)


def onboarding_jspb() -> str:
    req = desktop_pb2.DesktopRequest()
    req.complete_onboarding_request.SetInParent()
    return json.dumps(to_jspb(req), separators=(",", ":"))


def local_state_push(num_onboarded: int) -> web_pb2.WebRequest:
    push = web_pb2.WebRequest()
    push.update_local_state_request.local_state.accounts_info.num_onboarded_accounts = num_onboarded
    return push


class Harness(WebPage):
    """An offscreen page with the store bridge attached."""

    def __init__(self):
        super().__init__(QWebEngineProfile())  # off-the-record: no files, no shared state
        self.initial: list[web_pb2.WebRequest] = []
        self.requests: list[desktop_pb2.DesktopRequest] = []
        self.bridge = attach_bridge(self.page, lambda: list(self.initial), self.requests.append)
        self.replies: list[tuple] = []
        self.bridge.reply.connect(lambda *a: self.replies.append(a))

    def load(self, body: str, base: QUrl = STORE) -> None:
        super().load(body, base)


@pytest.fixture
def harness(qapp):
    h = Harness()
    yield h
    h.close()


# Page script that records what the bridge delivers, in window.log.
RECORDER = """
<script>
  window.log = [];
  window.seenAtStart = typeof window.v1Query;
  window.ask = function (request) {
    return v1Query({
      request: request,
      onSuccess: function (p) { log.push(["ok", p]); },
      onFailure: function (c, m) { log.push(["fail", c, m]); },
    });
  };
  window.listen = function () {
    return registerV1WebRequestHandler({
      persistent: true,
      onSuccess: function (p) { log.push(["push", p]); },
    });
  };
</script>
"""


# --- Injection ---------------------------------------------------------------------


def test_script_settings():
    script = bridge_script()
    assert script.injectionPoint() == QWebEngineScript.InjectionPoint.DocumentCreation
    assert script.worldId() == QWebEngineScript.ScriptWorldId.MainWorld
    assert not script.runsOnSubFrames()
    assert "QWebChannel" in script.sourceCode()
    assert "registerV1WebRequestHandler" in script.sourceCode()


def test_bridge_exists_before_page_scripts_run(harness):
    harness.load(RECORDER)
    assert harness.js("window.seenAtStart") == "function"


def test_all_four_functions_are_defined(harness):
    harness.load("")
    names = [
        "v1Query",
        "v1QueryCancel",
        "registerV1WebRequestHandler",
        "unregisterV1WebRequestHandler",
    ]
    assert harness.js(f"{json.dumps(names)}.map(n => typeof window[n])") == ["function"] * 4


def test_subframes_get_no_bridge(harness):
    harness.load('<iframe srcdoc="<p>x</p>"></iframe>')
    harness.wait_for("document.querySelector('iframe').contentDocument?.readyState === 'complete'")
    assert (
        harness.js("typeof document.querySelector('iframe').contentWindow.v1Query") == "undefined"
    )


def test_page_sees_no_binary_serialization_flag(harness):
    # Leave window.useBinaryProtoSerialization unset, or the page expects binary payloads.
    harness.load("")
    assert harness.js("typeof window.useBinaryProtoSerialization") == "undefined"


# --- v1Query round trip ------------------------------------------------------------


def test_v1query_reaches_python_and_success_reaches_page(harness):
    harness.load(RECORDER)
    query_id = harness.js(f"ask({json.dumps(onboarding_jspb())})")
    assert query_id >= 1
    assert harness.wait_for("log.length && log") == [["ok", ""]]


def test_page_request_is_forwarded(harness):
    # The install request a game page sends, as JSPB text.
    harness.load(RECORDER)
    harness.js("ask(JSON.stringify([['com.example.game', null, null, null, 1]]))")
    harness.wait_for("log.length")
    install = desktop_pb2.InstallGameRequest(
        package_name="com.example.game", platform=desktop_pb2.PLATFORM_ANDROID
    )
    assert harness.requests == [desktop_pb2.DesktopRequest(install_game_request=install)]


def test_decode_failure_reaches_on_failure(harness):
    harness.load(RECORDER)
    harness.js("ask('not json')")
    [entry] = harness.wait_for("log.length && log")
    assert entry[:2] == ["fail", DECODE_FAILURE]
    assert entry[2]


def test_query_ids_start_at_1_and_increase(harness):
    harness.load(RECORDER)
    ids = harness.js("[ask(''), ask(''), listen()]")
    assert ids == [1, 2, 3]


def test_calls_before_channel_is_ready_are_delivered(harness):
    # The page's first calls happen while QWebChannel is still connecting.
    harness.load(RECORDER + f"<script>ask({json.dumps(onboarding_jspb())}); listen();</script>")
    # The reply to the first queued call means the second (the registration) was flushed too.
    assert harness.wait_for("log.length && log") == [["ok", ""]]
    harness.bridge.push(local_state_push(1))
    assert harness.wait_for("log.length > 1 && log")[1][0] == "push"


# --- Pushes ------------------------------------------------------------------------


def test_push_reaches_registered_handler_repeatedly(harness):
    harness.load(RECORDER)
    harness.js("listen()")
    harness.spin(0.3)  # let the registration reach Python
    first, second = local_state_push(1), local_state_push(2)
    harness.bridge.push(first)
    harness.bridge.push(second)
    log = harness.wait_for("log.length >= 2 && log")
    assert log == [
        ["push", json.dumps(to_jspb(first), separators=(",", ":"))],
        ["push", json.dumps(to_jspb(second), separators=(",", ":"))],
    ]


def test_unregistered_handler_gets_no_push(harness):
    harness.load(RECORDER)
    harness.js("unregisterV1WebRequestHandler(listen())")
    harness.spin(0.3)
    harness.bridge.push(local_state_push(1))
    harness.spin(0.3)
    assert harness.js("log") == []


def test_reload_forgets_old_handlers(harness):
    harness.load(RECORDER)
    harness.js("[listen(), listen()]")
    harness.spin(0.3)
    assert harness.bridge._handlers == {1, 2}
    harness.load(RECORDER)  # a new document: its ids start at 1 again
    assert harness.bridge._handlers == set()
    harness.js(f"[ask({json.dumps(onboarding_jspb())}), listen()]")  # ids 1 (query), 2 (handler)
    harness.wait_for("log.length && log")
    harness.bridge.push(local_state_push(1))
    log = harness.wait_for("log.length > 1 && log")
    assert [entry[0] for entry in log] == ["ok", "push"]


def test_same_document_navigation_keeps_handlers(harness):
    # The store is a single-page app: pushState must not reset the bridge.
    harness.load(RECORDER)
    harness.js("[listen(), history.pushState({}, '', 'elsewhere')]")
    harness.spin(0.3)
    assert harness.bridge._handlers == {1}


# --- Only the store ----------------------------------------------------------------


def test_other_origins_get_no_answer(harness):
    harness.load(RECORDER, QUrl("https://example.com/"))
    harness.js(f"ask({json.dumps(onboarding_jspb())})")
    harness.spin(0.5)
    assert harness.js("log") == []
    assert harness.replies == []


# --- Initial state -----------------------------------------------------------------


def test_registered_handler_gets_initial_state_at_once(harness):
    harness.initial = [local_state_push(1), local_state_push(2)]
    harness.load(RECORDER + "<script>listen();</script>")
    log = harness.wait_for("log.length >= 2 && log")
    assert log == [
        ["push", json.dumps(to_jspb(local_state_push(1)), separators=(",", ":"))],
        ["push", json.dumps(to_jspb(local_state_push(2)), separators=(",", ":"))],
    ]


def test_second_handler_does_not_resend_to_the_first(harness):
    harness.initial = [local_state_push(1)]
    harness.load(
        RECORDER
        + """<script>
          window.second = [];
          listen();
          registerV1WebRequestHandler({persistent: true, onSuccess: (p) => second.push(p)});
        </script>"""
    )
    harness.wait_for("log.length >= 1 && second.length >= 1")
    harness.spin(0.3)
    assert harness.js("log.length") == 1
    assert harness.js("second.length") == 1
