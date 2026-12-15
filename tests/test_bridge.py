"""The Python end of the store bridge: query dispatch, replies, handlers and pushes.

Drives Bridge.query directly, the way the shim calls it through QWebChannel.
No browser: replies are collected from the signal, through
direct connections, which need no application object or event loop.
"""

import json
import logging

import pytest
from PySide6.QtCore import QUrl

from recess import constants
from recess.proto import from_jspb, to_jspb
from recess.proto.defs.play.games.battlestar.client.v1.proto import (
    desktop_pb2,
    web_pb2,
)
from recess.store.bridge import DECODE_FAILURE, EMPTY_REQUEST, Bridge

STORE = QUrl(constants.STORE_URL)


class Page:
    """Stands in for the page: its current URL, and every reply the bridge sends it."""

    def __init__(self, url: QUrl = STORE, initial: list[web_pb2.WebRequest] | None = None):
        self.url = url
        self.initial = initial or []  # what a new handler gets; nothing unless a test says so
        self.initial_calls = 0
        self.replies: list[tuple[int, bool, int, str]] = []
        self.requests: list[desktop_pb2.DesktopRequest] = []  # what the bridge forwarded
        self.on_request = self.requests.append
        self.bridge = Bridge(lambda: self.url, self._initial, self._on_request)
        self.bridge.reply.connect(lambda *args: self.replies.append(args))

    def query(self, kind: str, query_id: int, request: str = "", persistent: bool = False):
        self.bridge.query(kind, query_id, request, persistent)

    def register(self, query_id: int):
        self.query("registerV1WebRequestHandler", query_id, "", True)

    def _on_request(self, request: desktop_pb2.DesktopRequest) -> None:
        self.on_request(request)

    def _initial(self) -> list[web_pb2.WebRequest]:
        self.initial_calls += 1
        return list(self.initial)


@pytest.fixture
def page() -> Page:
    return Page()


def desktop_request(**oneof) -> str:
    req = desktop_pb2.DesktopRequest(**oneof)
    return json.dumps(to_jspb(req), separators=(",", ":"))


def onboarding() -> str:
    req = desktop_pb2.DesktopRequest()
    req.complete_onboarding_request.SetInParent()
    return json.dumps(to_jspb(req), separators=(",", ":"))


def local_state_push(num_onboarded: int = 1) -> web_pb2.WebRequest:
    push = web_pb2.WebRequest()
    push.update_local_state_request.local_state.accounts_info.num_onboarded_accounts = num_onboarded
    return push


# --- v1Query -----------------------------------------------------------------------


def test_v1query_is_answered_with_empty_success(page):
    page.query("v1Query", 1, onboarding())
    assert page.replies == [(1, True, 0, "")]


def test_v1query_logs_which_request(page, caplog):
    with caplog.at_level(logging.INFO, logger="recess.store.bridge"):
        page.query("v1Query", 1, onboarding())
    assert "complete_onboarding_request" in caplog.text


def test_v1query_with_lifecycle_request(page):
    req = desktop_request(
        install_game_request=desktop_pb2.InstallGameRequest(package_name="com.example.game")
    )
    page.query("v1Query", 7, req)
    assert page.replies == [(7, True, 0, "")]


# --- Forwarding --------------------------------------------------------------------


def test_v1query_forwards_the_decoded_request(page):
    install = desktop_pb2.InstallGameRequest(
        package_name="com.example.game", platform=desktop_pb2.PLATFORM_ANDROID
    )
    page.query("v1Query", 1, desktop_request(install_game_request=install))
    assert page.requests == [desktop_pb2.DesktopRequest(install_game_request=install)]


def test_every_kind_is_forwarded_not_only_lifecycle(page):
    page.query("v1Query", 1, onboarding())
    page.query("v1Query", 2, desktop_request(user_interaction_request={}))
    assert [r.WhichOneof("request") for r in page.requests] == [
        "complete_onboarding_request",
        "user_interaction_request",
    ]


def test_each_query_is_forwarded_once_in_order(page):
    for n, name in enumerate(["a", "b", "c"], start=1):
        launch = desktop_pb2.LaunchGameRequest(package_name=name)
        page.query("v1Query", n, desktop_request(launch_game_request=launch))
    assert [r.launch_game_request.package_name for r in page.requests] == ["a", "b", "c"]


def test_reply_is_sent_before_forwarding(page):
    # onSuccess means "received": the page must not wait for the work.
    seen = []
    page.on_request = lambda _: seen.append(list(page.replies))
    page.query("v1Query", 1, onboarding())
    assert seen == [[(1, True, 0, "")]]


def test_failing_handler_still_answers_and_is_logged(page, caplog):
    def boom(_):
        raise RuntimeError("handler bug")

    page.on_request = boom
    with caplog.at_level(logging.ERROR, logger="recess.store.bridge"):
        page.query("v1Query", 1, onboarding())
    assert page.replies == [(1, True, 0, "")]
    [record] = [r for r in caplog.records if r.levelno == logging.ERROR]
    assert "complete_onboarding_request" in record.getMessage()
    assert record.exc_info and isinstance(record.exc_info[1], RuntimeError)  # traceback kept


def test_bridge_keeps_working_after_a_handler_fails(page):
    calls = []

    def flaky(request):
        calls.append(request)
        if len(calls) == 1:
            raise RuntimeError("first one fails")

    page.on_request = flaky
    page.query("v1Query", 1, onboarding())
    page.query("v1Query", 2, onboarding())
    assert page.replies == [(1, True, 0, ""), (2, True, 0, "")]
    assert len(calls) == 2


@pytest.mark.parametrize("request_text", ["not json", "[[]", '"x"', "[]", "[null]"])
def test_failed_queries_are_not_forwarded(page, request_text):
    page.query("v1Query", 1, request_text)
    assert page.requests == []


@pytest.mark.parametrize(
    "kind",
    ["registerV1WebRequestHandler", "v1QueryCancel", "registerV1WebRequestHandlerCancel", "other"],
)
def test_other_kinds_are_not_forwarded(page, kind):
    page.query(kind, 1, onboarding())
    assert page.requests == []


def test_queries_from_other_pages_are_not_forwarded():
    page = Page(QUrl("https://evil.example/"))
    page.query("v1Query", 1, onboarding())
    assert page.requests == []


@pytest.mark.parametrize(
    "request_text",
    ["", "not json", "[", "5", "null", '"text"', "{}", '[null,"yes"]'],
    ids=["empty", "not-json", "truncated", "number", "null", "string", "object", "bad-field"],
)
def test_undecodable_v1query_fails_with_decode_code(page, request_text):
    page.query("v1Query", 3, request_text)
    [(query_id, ok, code, message)] = page.replies
    assert (query_id, ok, code) == (3, False, DECODE_FAILURE)
    assert message


def test_decode_failure_message_names_the_field(page):
    page.query("v1Query", 3, '[null,"yes"]')
    assert "launch_game_request" in page.replies[0][3]


@pytest.mark.parametrize("request_text", ["[]", "[null,null,null]"])
def test_request_with_no_oneof_set_fails_with_empty_code(page, request_text):
    page.query("v1Query", 4, request_text)
    assert page.replies == [(4, False, EMPTY_REQUEST, "no request set")]


def test_unknown_request_field_counts_as_empty(page):
    # A DesktopRequest field newer than our schema decodes to an empty message.
    page.query("v1Query", 5, json.dumps([None] * 99 + [[]]))
    assert page.replies == [(5, False, EMPTY_REQUEST, "no request set")]


def test_each_query_gets_its_own_reply(page):
    page.query("v1Query", 1, onboarding())
    page.query("v1Query", 2, "")
    page.query("v1Query", 3, onboarding())
    assert [(r[0], r[1]) for r in page.replies] == [(1, True), (2, False), (3, True)]


# --- Handlers and pushes -----------------------------------------------------------


def test_registering_sends_nothing_by_itself(page):
    page.register(1)
    assert page.replies == []


def test_push_reaches_every_registered_handler(page):
    page.register(1)
    page.register(2)
    page.bridge.push(local_state_push())
    assert sorted(r[0] for r in page.replies) == [1, 2]
    assert all(ok and code == 0 for _, ok, code, _ in page.replies)


def test_push_payload_is_compact_jspb_of_the_web_request(page):
    page.register(1)
    push = local_state_push(num_onboarded=3)
    page.bridge.push(push)
    [(_, _, _, payload)] = page.replies
    assert " " not in payload
    assert payload == json.dumps(to_jspb(push), separators=(",", ":"))
    assert from_jspb(json.loads(payload), web_pb2.WebRequest) == push


def test_push_payload_is_identified_by_its_oneof(page):
    page.register(1)
    page.bridge.push(local_state_push())
    decoded = from_jspb(json.loads(page.replies[0][3]), web_pb2.WebRequest)
    assert decoded.WhichOneof("request") == "update_local_state_request"


def test_handlers_receive_every_push(page):
    page.register(1)
    page.bridge.push(local_state_push(1))
    page.bridge.push(local_state_push(2))
    assert [r[0] for r in page.replies] == [1, 1]
    assert page.replies[0][3] != page.replies[1][3]


def test_push_without_handlers_sends_nothing(page, caplog):
    with caplog.at_level(logging.DEBUG, logger="recess.store.bridge"):
        page.bridge.push(local_state_push())
    assert page.replies == []
    assert "update_local_state_request" in caplog.text


def test_registering_the_same_id_twice_pushes_once(page):
    page.register(1)
    page.register(1)
    page.bridge.push(local_state_push())
    assert len(page.replies) == 1


def test_unregistered_handler_gets_no_more_pushes(page):
    page.register(1)
    page.register(2)
    page.query("registerV1WebRequestHandlerCancel", 1)
    page.bridge.push(local_state_push())
    assert [r[0] for r in page.replies] == [2]


def test_unregistering_an_unknown_id_is_harmless(page):
    page.query("registerV1WebRequestHandlerCancel", 42)
    page.register(1)
    page.bridge.push(local_state_push())
    assert [r[0] for r in page.replies] == [1]


def test_v1query_ids_are_not_handlers(page):
    page.query("v1Query", 1, onboarding())
    page.replies.clear()
    page.bridge.push(local_state_push())
    assert page.replies == []


def test_reset_forgets_handlers(page):
    # After a reload the page's ids restart at 1: stale handlers must not get pushes.
    page.register(1)
    page.register(2)
    page.bridge.reset()
    page.bridge.push(local_state_push())
    assert page.replies == []


def test_handlers_registered_after_reset_get_pushes(page):
    page.register(1)
    page.bridge.reset()
    page.register(3)
    page.bridge.push(local_state_push())
    assert [r[0] for r in page.replies] == [3]


# --- Cancel and unknown kinds ------------------------------------------------------


def test_v1query_cancel_sends_nothing(page):
    page.query("v1QueryCancel", 1)
    assert page.replies == []


def test_unknown_kind_is_ignored_and_logged(page, caplog):
    with caplog.at_level(logging.WARNING, logger="recess.store.bridge"):
        page.query("somethingElse", 1, onboarding())
    assert page.replies == []
    assert "somethingElse" in caplog.text


# --- Only the store may use the bridge ---------------------------------------------


@pytest.mark.parametrize(
    "url",
    [
        "https://accounts.google.com/signin",
        "http://play.google.com/googleplaygamesfe/",
        "https://play.google.com.evil.example/",
        "https://evil.example/play.google.com",
        "about:blank",
        "",
    ],
)
def test_queries_from_other_pages_are_ignored(url, caplog):
    page = Page(QUrl(url))
    with caplog.at_level(logging.WARNING, logger="recess.store.bridge"):
        page.query("v1Query", 1, onboarding())
        page.register(2)
    page.bridge.push(local_state_push())
    assert page.replies == []
    assert "ignoring" in caplog.text


def test_any_store_path_is_accepted():
    page = Page(QUrl("https://play.google.com/store/games?hl=en"))
    page.query("v1Query", 1, onboarding())
    assert page.replies == [(1, True, 0, "")]


def test_page_url_is_read_on_every_query():
    page = Page(QUrl("https://accounts.google.com/"))
    page.query("v1Query", 1, onboarding())
    page.url = STORE
    page.query("v1Query", 2, onboarding())
    assert page.replies == [(2, True, 0, "")]


# --- Initial state for new handlers ------------------------------------------------


def settings_push() -> web_pb2.WebRequest:
    push = web_pb2.WebRequest()
    push.user_settings_state.game_auto_update_enabled = True
    return push


def initial_pushes() -> list[web_pb2.WebRequest]:
    return [settings_push(), local_state_push(1)]


def decoded(payload: str) -> web_pb2.WebRequest:
    return from_jspb(json.loads(payload), web_pb2.WebRequest)


def test_new_handler_gets_initial_requests_in_order():
    page = Page(initial=initial_pushes())
    page.register(1)
    assert [(r[0], r[1], r[2]) for r in page.replies] == [(1, True, 0), (1, True, 0)]
    assert [decoded(r[3]) for r in page.replies] == initial_pushes()


def test_each_new_handler_gets_initial_requests_once():
    page = Page(initial=initial_pushes())
    page.register(1)
    page.register(2)
    assert [r[0] for r in page.replies] == [1, 1, 2, 2]


def test_initial_state_is_read_on_every_registration():
    page = Page(initial=[local_state_push(1)])
    page.register(1)
    page.initial = [local_state_push(2)]  # e.g. onboarding completed in between
    page.register(2)
    assert page.initial_calls == 2
    assert decoded(page.replies[0][3]) == local_state_push(1)
    assert decoded(page.replies[1][3]) == local_state_push(2)


def test_v1query_does_not_send_initial_requests():
    page = Page(initial=initial_pushes())
    page.query("v1Query", 1, onboarding())
    assert page.replies == [(1, True, 0, "")]
    assert page.initial_calls == 0


def test_registration_from_other_pages_gets_no_initial_requests():
    page = Page(QUrl("https://accounts.google.com/"), initial=initial_pushes())
    page.register(1)
    assert page.replies == []
    assert page.initial_calls == 0


def test_push_after_registration_reaches_each_handler_once():
    page = Page(initial=[settings_push()])
    page.register(1)
    page.register(2)
    page.replies.clear()
    page.bridge.push(local_state_push(3))
    assert sorted(r[0] for r in page.replies) == [1, 2]


def test_handler_registered_after_reset_gets_initial_requests():
    page = Page(initial=[settings_push()])
    page.register(1)
    page.bridge.reset()
    page.replies.clear()
    page.register(1)  # a reloaded page reuses id 1
    assert [r[0] for r in page.replies] == [1]
