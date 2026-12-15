"""The daemon's control protocol: commands and answers as JSON lines, the
codec's round trips, and everything it must refuse."""

import json

import pytest
from google.protobuf import json_format

from recess.host import control
from recess.host.control import (
    BadMessage,
    Failure,
    Replies,
    Request,
    StateAnswer,
    Status,
    Subscribe,
    decode_answer,
    decode_command,
    encode_answer,
    encode_command,
)
from recess.host.pcs_host import AndroidState, InstalledApp, Session
from recess.proto.defs.play.games.battlestar.service.v1.proto import ipc_pb2

DEVICE_ID = 0xF123456789ABCDEF


def locale() -> ipc_pb2.Datagram:
    d = ipc_pb2.Datagram()
    d.set_locale_request.language = "en"
    return d


def reply(to: str, terminal: bool = True) -> ipc_pb2.Datagram:
    d = ipc_pb2.Datagram(response_to=to, terminal_response=terminal)
    d.empty_response.SetInParent()
    return d


def user_state() -> ipc_pb2.AndroidUserState:
    s = ipc_pb2.AndroidUserState()
    s.user_id.SetInParent()
    s.phonesky_readiness_state.device_id = DEVICE_ID
    s.android_accounts.accounts.add(account_email="a@b.c", auth_status="Ok")
    return s


def full_state() -> AndroidState:
    pcs = ipc_pb2.PlayClientServiceState()
    pcs.mode = 2
    return AndroidState(connected=True, user=user_state(), pcs=pcs)


def command_line(obj) -> bytes:
    return json.dumps(obj).encode() + b"\n"


def request_line(datagram, **extra) -> bytes:
    return command_line({"op": "request", "datagram": datagram, **extra})


# --- commands -------------------------------------------------------------------------------


@pytest.mark.parametrize(
    "command",
    [Status(), Subscribe(), Request(locale()), Request(locale(), timeout=2.5)],
    ids=["status", "subscribe", "request", "request-timeout"],
)
def test_commands_round_trip(command):
    assert decode_command(encode_command(command)) == command


def test_commands_are_one_json_line():
    line = encode_command(Request(locale(), timeout=10))
    assert line.endswith(b"\n") and line.count(b"\n") == 1
    assert json.loads(line) == {
        "op": "request",
        "datagram": {"set_locale_request": {"language": "en"}},
        "timeout": 10,
    }
    assert json.loads(encode_command(Status())) == {"op": "status"}
    assert json.loads(encode_command(Subscribe())) == {"op": "subscribe"}


def test_proto_field_names_not_camel_case():
    d = locale()
    d.request_id = "7"
    assert b'"request_id"' in encode_command(Request(d))


def test_a_request_without_timeout_gets_the_default():
    command = decode_command(request_line({"set_locale_request": {}}))
    assert command == Request(command.datagram, control.DEFAULT_TIMEOUT)


def test_an_integer_timeout_becomes_a_float():
    command = decode_command(request_line({"set_locale_request": {}}, timeout=5))
    assert command.timeout == 5.0 and isinstance(command.timeout, float)


def test_the_longest_timeout_is_allowed():
    line = request_line({"set_locale_request": {}}, timeout=control.MAX_TIMEOUT)
    assert decode_command(line).timeout == control.MAX_TIMEOUT


def test_a_clients_own_request_id_is_allowed():
    """PcsHost.request() replaces it with its own."""
    line = request_line({"request_id": "7", "set_locale_request": {}})
    assert decode_command(line).datagram.request_id == "7"


def test_extra_keys_are_ignored():
    assert decode_command(command_line({"op": "status", "verbose": True})) == Status()


@pytest.mark.parametrize(
    "line, error",
    [
        (b"not json\n", "not JSON"),
        (b"\xff\xfe\n", "not JSON"),
        (b"[" * 100_000, "not JSON"),
        (b"[]\n", "not a JSON object"),
        (b'"status"\n', "not a JSON object"),
        (command_line({}), "unknown op None"),
        (command_line({"op": "reboot"}), "unknown op 'reboot'"),
        (command_line({"op": ["status"]}), "unknown op"),
        (command_line({"op": "STATUS"}), "unknown op"),
    ],
    ids=[
        "text",
        "not-utf8",
        "deep-nesting",
        "array",
        "string",
        "no-op",
        "unknown-op",
        "op-not-a-string",
        "op-wrong-case",
    ],
)
def test_bad_commands_are_refused(line, error):
    with pytest.raises(BadMessage, match=error):
        decode_command(line)


@pytest.mark.parametrize("timeout", [True, False, 0, -1, control.MAX_TIMEOUT + 1, "10", None, [10]])
def test_bad_timeouts_are_refused(timeout):
    with pytest.raises(BadMessage, match="timeout"):
        decode_command(request_line({"set_locale_request": {}}, timeout=timeout))


@pytest.mark.parametrize("raw", [b"NaN", b"Infinity", b"-Infinity", b"1e999"])
def test_non_finite_timeouts_are_refused(raw):
    line = b'{"op": "request", "datagram": {"set_locale_request": {}}, "timeout": ' + raw + b"}"
    with pytest.raises(BadMessage, match="timeout"):
        decode_command(line)


@pytest.mark.parametrize(
    "datagram, error",
    [
        (None, "Datagram must be an object"),
        ("set_locale_request", "Datagram must be an object"),
        ([], "Datagram must be an object"),
        ({"set_locale_reqest": {}}, "bad Datagram"),
        ({"request_id": {"a": 1}}, "bad Datagram"),
        ({"set_locale_request": {"language": 5}}, "bad Datagram"),
        ({}, "no request in it"),
        ({"request_id": "1"}, "no request in it"),
        ({"response_to": "5", "terminal_response": True, "empty_response": {}}, "no request"),
        ({"response_to": "5", "set_locale_request": {}}, "can't be sent as a request"),
        ({"terminal_response": True, "set_locale_request": {}}, "can't be sent as a request"),
        ({"stop_trace_response": {}, "set_locale_request": {}}, "can't be sent as a request"),
    ],
    ids=[
        "missing",
        "string",
        "array",
        "misspelled-field",
        "wrong-type",
        "wrong-nested-type",
        "empty",
        "only-an-id",
        "a-reply",
        "with-response-to",
        "with-terminal",
        "with-a-response-body",
    ],
)
def test_bad_datagrams_are_refused(datagram, error):
    obj = {"op": "request"} if datagram is None else {"op": "request", "datagram": datagram}
    with pytest.raises(BadMessage, match=error):
        decode_command(command_line(obj))


def test_deeply_nested_datagram_is_refused(monkeypatch):
    """ParseDict recurses: a nesting it can't handle is a bad message, not a crashed thread."""

    def overflow(value, message):
        raise RecursionError("maximum recursion depth exceeded")

    monkeypatch.setattr(json_format, "ParseDict", overflow)
    with pytest.raises(BadMessage, match="bad Datagram"):
        decode_command(request_line({"set_locale_request": {}}))


def test_bad_message_is_a_value_error():
    assert issubclass(BadMessage, ValueError)


# --- answers --------------------------------------------------------------------------------


@pytest.mark.parametrize(
    "answer",
    [
        StateAnswer(full_state()),
        StateAnswer(AndroidState(connected=False, user=None, pcs=None)),
        StateAnswer(AndroidState(connected=True, user=None, pcs=ipc_pb2.PlayClientServiceState())),
        Replies([reply("1", terminal=False), reply("1")]),
        Replies([]),
        Failure("PCS isn't connected", "Disconnected"),
    ],
    ids=["state", "no-state", "empty-pcs-state", "replies", "no-replies", "failure"],
)
def test_answers_round_trip(answer):
    assert decode_answer(encode_answer(answer)) == answer


def test_state_answer_on_the_wire():
    line = encode_answer(StateAnswer(full_state()))
    assert line.endswith(b"\n") and line.count(b"\n") == 1
    obj = json.loads(line)
    assert obj["ok"] is True
    assert set(obj["state"]) == {
        "connected",
        "session",
        "error",
        "boot",
        "arm_translation",
        "apps",
        "running",
        "user_state",
        "pcs_state",
    }
    readiness = obj["state"]["user_state"]["phonesky_readiness_state"]
    assert readiness["device_id"] == str(DEVICE_ID)  # 64-bit: a string, never a lossy float
    assert obj["state"]["pcs_state"] == {"mode": "MODE_IDLE"}  # enums by name


def test_no_state_is_null_not_empty():
    """ "No state yet" and "PCS sent an empty state" stay different."""
    obj = json.loads(encode_answer(StateAnswer(AndroidState(False, None, None))))
    assert obj["state"] == {
        "connected": False,
        "session": "stopped",
        "error": None,
        "boot": 0,
        "arm_translation": None,
        "apps": None,
        "running": None,
        "user_state": None,
        "pcs_state": None,
    }
    empty = AndroidState(True, None, ipc_pb2.PlayClientServiceState())
    assert json.loads(encode_answer(StateAnswer(empty)))["state"]["pcs_state"] == {}


def test_a_decoded_state_has_its_device_id():
    answer = decode_answer(encode_answer(StateAnswer(full_state())))
    assert answer.state.device_id == str(DEVICE_ID)


def test_replies_and_failure_on_the_wire():
    obj = json.loads(encode_answer(Replies([reply("3")])))
    assert obj == {
        "ok": True,
        "replies": [{"response_to": "3", "terminal_response": True, "empty_response": {}}],
    }
    obj = json.loads(encode_answer(Failure("no", "TimeoutError")))
    assert obj == {"ok": False, "error": "no", "kind": "TimeoutError"}


def test_failure_names_the_exception():
    assert Failure.of(TimeoutError("too slow")) == Failure("too slow", "TimeoutError")
    assert Failure.of(BadMessage("not JSON")) == Failure("not JSON", "BadMessage")


def test_encoding_something_else_is_a_bug():
    with pytest.raises(TypeError, match="not an answer"):
        encode_answer(Status())  # type: ignore[arg-type]


@pytest.mark.parametrize(
    "obj, error",
    [
        ({"ok": False}, "error and kind"),
        ({"ok": False, "error": "x"}, "error and kind"),
        ({"ok": False, "error": 1, "kind": "X"}, "error and kind"),
        ({"ok": True, "state": []}, "bad state"),
        ({"ok": True, "state": {}}, "bad state"),
        ({"ok": True, "state": {"connected": "yes"}}, "bad state"),
        ({"ok": True, "state": {"connected": True, "user_state": []}}, "must be an object"),
        ({"ok": True, "state": {"connected": True, "pcs_state": {"nope": 1}}}, "bad Play"),
        ({"ok": True, "replies": [1]}, "must be an object"),
        ({"ok": True, "replies": {}}, "not an answer"),
        ({"ok": True}, "not an answer"),
    ],
    ids=[
        "failure-empty",
        "failure-no-kind",
        "failure-wrong-type",
        "state-array",
        "state-empty",
        "connected-not-bool",
        "user-state-array",
        "pcs-state-unknown-field",
        "reply-not-object",
        "replies-not-list",
        "nothing",
    ],
)
def test_bad_answers_are_refused(obj, error):
    with pytest.raises(BadMessage, match=error):
        decode_answer(command_line(obj))


def test_a_state_without_the_optional_keys_has_no_state():
    answer = decode_answer(command_line({"ok": True, "state": {"connected": True}}))
    assert answer == StateAnswer(AndroidState(connected=True, user=None, pcs=None))


# --- the session phase ----------------------------------------------------------------------


@pytest.mark.parametrize("session", list(Session))
def test_every_session_phase_round_trips(session):
    state = AndroidState(connected=False, user=None, pcs=None, session=session)
    assert decode_answer(encode_answer(StateAnswer(state))).state.session is session


def test_a_failure_reason_round_trips():
    state = AndroidState(False, None, None, Session.FAILED, "Waydroid isn't installed")
    obj = json.loads(encode_answer(StateAnswer(state)))
    assert obj["state"]["session"] == "failed"
    assert obj["state"]["error"] == "Waydroid isn't installed"
    assert decode_answer(encode_answer(StateAnswer(state))) == StateAnswer(state)


def test_a_state_without_session_is_stopped():
    """A daemon from before the session phase existed sends none."""
    answer = decode_answer(command_line({"ok": True, "state": {"connected": False}}))
    assert answer.state.session is Session.STOPPED and answer.state.error is None


@pytest.mark.parametrize(
    "state, error",
    [
        ({"connected": True, "session": "sleeping"}, "bad session"),
        ({"connected": True, "session": 3}, "bad session"),
        ({"connected": True, "session": "failed", "error": 5}, "bad state error"),
        ({"connected": True, "boot": "60"}, "bad boot progress"),
        ({"connected": True, "boot": True}, "bad boot progress"),
        ({"connected": True, "boot": 60.5}, "bad boot progress"),
        ({"connected": True, "arm_translation": 1}, "bad arm_translation"),
        ({"connected": True, "arm_translation": "true"}, "bad arm_translation"),
        ({"connected": True, "apps": {}}, "bad apps"),
        ({"connected": True, "apps": ["a"]}, "bad app"),
        ({"connected": True, "apps": [{"package": "", "version_code": 1}]}, "bad app"),
        ({"connected": True, "apps": [{"package": "a", "version_code": "1"}]}, "bad app"),
        ({"connected": True, "apps": [{"package": "a", "version_code": True}]}, "bad app"),
        (
            {"connected": True, "apps": [{"package": "a", "version_code": 1, "installed_ms": 1.5}]},
            "bad app",
        ),
        ({"connected": True, "running": "com.ludo.king"}, "bad running"),
        ({"connected": True, "running": {}}, "bad running"),
        ({"connected": True, "running": [1]}, "bad running"),
        ({"connected": True, "running": ["a", None]}, "bad running"),
    ],
    ids=[
        "unknown-session",
        "session-not-a-string",
        "error-not-a-string",
        "boot-a-string",
        "boot-a-bool",
        "boot-a-float",
        "arm-translation-a-number",
        "arm-translation-a-string",
        "apps-not-a-list",
        "app-not-an-object",
        "app-without-a-package",
        "app-version-a-string",
        "app-version-a-bool",
        "app-time-a-float",
        "running-a-string",
        "running-an-object",
        "running-a-number",
        "running-with-null",
    ],
)
def test_bad_session_fields_are_refused(state, error):
    with pytest.raises(BadMessage, match=error):
        decode_answer(command_line({"ok": True, "state": state}))


def test_the_socket_is_in_the_runtime_dir(monkeypatch, tmp_path):
    monkeypatch.setenv("XDG_RUNTIME_DIR", str(tmp_path))
    assert control.socket_path() == tmp_path / "recess" / "pcs.sock"


# --- boot progress --------------------------------------------------------------------------


def test_boot_progress_round_trips():
    state = AndroidState(False, None, None, Session.RUNNING, boot=60)
    assert json.loads(encode_answer(StateAnswer(state)))["state"]["boot"] == 60
    assert decode_answer(encode_answer(StateAnswer(state))) == StateAnswer(state)


def test_a_state_without_boot_progress_has_none():
    """A daemon from before boot progress existed sends none."""
    answer = decode_answer(command_line({"ok": True, "state": {"connected": False}}))
    assert answer.state.boot == 0


@pytest.mark.parametrize("supported", [True, False, None])
def test_arm_translation_round_trips(supported):
    state = AndroidState(False, None, None, Session.RUNNING, arm_translation=supported)
    assert json.loads(encode_answer(StateAnswer(state)))["state"]["arm_translation"] is supported
    assert decode_answer(encode_answer(StateAnswer(state))) == StateAnswer(state)


def test_a_state_without_arm_translation_doesnt_know():
    """A daemon from before the check sends none."""
    answer = decode_answer(command_line({"ok": True, "state": {"connected": False}}))
    assert answer.state.arm_translation is None


@pytest.mark.parametrize(
    "apps",
    [None, (), (InstalledApp("com.ludo.king", 425, 1_797_088_503_000), InstalledApp("a.b", 1))],
)
def test_apps_round_trip(apps):
    state = AndroidState(False, None, None, Session.RUNNING, apps=apps)
    assert decode_answer(encode_answer(StateAnswer(state))) == StateAnswer(state)


def test_an_apps_install_time_is_optional():
    line = command_line(
        {"ok": True, "state": {"connected": True, "apps": [{"package": "a", "version_code": 2}]}}
    )
    assert decode_answer(line).state.apps == (InstalledApp("a", 2, 0),)


@pytest.mark.parametrize("running", [None, (), ("com.ludo.king", "com.rovio.baba")])
def test_running_round_trips(running):
    state = AndroidState(False, None, None, Session.RUNNING, running=running)
    assert decode_answer(encode_answer(StateAnswer(state))) == StateAnswer(state)


def test_running_is_a_list_on_the_wire():
    state = AndroidState(False, None, None, Session.RUNNING, running=("com.ludo.king",))
    assert json.loads(encode_answer(StateAnswer(state)))["state"]["running"] == ["com.ludo.king"]


def test_a_state_without_running_doesnt_know():
    """An older daemon sends none."""
    answer = decode_answer(command_line({"ok": True, "state": {"connected": False}}))
    assert answer.state.running is None
