"""The daemon's control protocol: commands and answers, one JSON object per line, on a Unix
socket in the user's runtime folder.

→ {"op": "status"}
← {"ok": true, "state": {"connected": true, "session": "running", "error": null, "boot": 94,
                        "user_state": {…}, "pcs_state": {…}}}

→ {"op": "request", "datagram": {"set_locale_request": {}}, "timeout": 10}
← {"ok": true, "replies": [{"response_to": "3", "terminal_response": true, "empty_response": {}}]}
← {"ok": false, "error": "PCS isn't connected", "kind": "Disconnected"}

→ {"op": "subscribe"}
← {"ok": true, "state": {…}}      the current state at once, then one line per change,
← {"ok": true, "state": {…}}      for as long as the client stays connected

The device id is in user_state.phonesky_readiness_state.device_id (a decimal string).
"""

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any, ClassVar

from google.protobuf import json_format
from google.protobuf.message import Message

from recess.core import files
from recess.host.pcs_host import AndroidState, InstalledApp, Session
from recess.proto.defs.play.games.battlestar.service.v1.proto import ipc_pb2

DEFAULT_TIMEOUT = 30.0
MAX_TIMEOUT = 600.0


def socket_path() -> Path:
    """Where the daemon listens: per user, private, gone at logout."""
    return files.runtime_dir() / "pcs.sock"


class BadMessage(ValueError):
    """A line that isn't a valid command or answer."""


# --- commands -------------------------------------------------------------------------------


@dataclass(frozen=True)
class Status:
    OP: ClassVar[str] = "status"


@dataclass(frozen=True)
class Subscribe:
    OP: ClassVar[str] = "subscribe"


@dataclass(frozen=True)
class Request:
    OP: ClassVar[str] = "request"
    datagram: ipc_pb2.Datagram
    timeout: float = DEFAULT_TIMEOUT


type Command = Status | Subscribe | Request


# --- answers --------------------------------------------------------------------------------


@dataclass(frozen=True)
class StateAnswer:
    state: AndroidState


@dataclass(frozen=True)
class Replies:
    replies: list[ipc_pb2.Datagram]


@dataclass(frozen=True)
class Failure:
    error: str
    kind: str  # the exception's class name: Disconnected, UnknownMessage, TimeoutError, …

    @classmethod
    def of(cls, e: Exception) -> "Failure":
        return cls(str(e), type(e).__name__)


type Answer = StateAnswer | Replies | Failure


# --- the codec: the only code that knows the JSON field names -------------------------------


def encode_command(command: Command) -> bytes:
    body: dict[str, Any] = {"op": command.OP}
    if isinstance(command, Request):
        body["datagram"] = _to_json(command.datagram)
        body["timeout"] = command.timeout
    return _line(body)


def decode_command(line: bytes) -> Command:
    obj = _object(line)
    match obj.get("op"):
        case Status.OP:
            return Status()
        case Subscribe.OP:
            return Subscribe()
        case Request.OP:
            timeout = obj.get("timeout", DEFAULT_TIMEOUT)
            # bool is an int in Python: rule it out explicitly
            if isinstance(timeout, bool) or not isinstance(timeout, int | float):
                raise BadMessage("timeout must be a number")
            if not 0 < timeout <= MAX_TIMEOUT:
                raise BadMessage(f"timeout must be within (0, {MAX_TIMEOUT}]")
            return Request(_request_datagram(obj.get("datagram")), float(timeout))
        case op:
            raise BadMessage(f"unknown op {op!r}")


def encode_answer(answer: Answer) -> bytes:
    match answer:
        case StateAnswer(state):
            return _line(
                {
                    "ok": True,
                    "state": {
                        "connected": state.connected,
                        "session": state.session.value,
                        "error": state.error,
                        "boot": state.boot,
                        "arm_translation": state.arm_translation,
                        "apps": _apps_to_json(state.apps),
                        "running": None if state.running is None else list(state.running),
                        "user_state": _to_json(state.user),
                        "pcs_state": _to_json(state.pcs),
                    },
                }
            )
        case Replies(replies):
            return _line({"ok": True, "replies": [_to_json(r) for r in replies]})
        case Failure(error, kind):
            return _line({"ok": False, "error": error, "kind": kind})
        case _:
            raise TypeError(f"not an answer: {answer!r}")


def decode_answer(line: bytes) -> Answer:
    obj = _object(line)
    if obj.get("ok") is False:
        error, kind = obj.get("error"), obj.get("kind")
        if not isinstance(error, str) or not isinstance(kind, str):
            raise BadMessage("a failure needs error and kind")
        return Failure(error, kind)
    if "state" in obj:
        s = obj["state"]
        if not isinstance(s, dict) or not isinstance(s.get("connected"), bool):
            raise BadMessage("bad state")
        try:
            session = Session(s.get("session", Session.STOPPED))
        except ValueError as e:
            raise BadMessage(f"bad session {s.get('session')!r}") from e
        error = s.get("error")
        if error is not None and not isinstance(error, str):
            raise BadMessage("bad state error")
        boot = s.get("boot", 0)
        if isinstance(boot, bool) or not isinstance(boot, int):
            raise BadMessage("bad boot progress")
        arm_translation = s.get("arm_translation")
        if arm_translation is not None and not isinstance(arm_translation, bool):
            raise BadMessage("bad arm_translation")
        apps = _apps_from_json(s.get("apps"))
        running = s.get("running")
        if running is not None:
            if not isinstance(running, list) or not all(isinstance(p, str) for p in running):
                raise BadMessage("bad running")
            running = tuple(running)
        return StateAnswer(
            AndroidState(
                connected=s["connected"],
                user=_optional(s.get("user_state"), ipc_pb2.AndroidUserState),
                pcs=_optional(s.get("pcs_state"), ipc_pb2.PlayClientServiceState),
                session=session,
                error=error,
                boot=boot,
                arm_translation=arm_translation,
                apps=apps,
                running=running,
            )
        )
    if "replies" in obj and isinstance(obj["replies"], list):
        return Replies([_from_json(r, ipc_pb2.Datagram) for r in obj["replies"]])
    raise BadMessage("not an answer")


def _apps_to_json(apps: tuple[InstalledApp, ...] | None) -> list[dict[str, Any]] | None:
    if apps is None:
        return None
    return [
        {"package": a.package, "version_code": a.version_code, "installed_ms": a.installed_ms}
        for a in apps
    ]


def _apps_from_json(value: Any) -> tuple[InstalledApp, ...] | None:
    if value is None:
        return None
    if not isinstance(value, list):
        raise BadMessage("bad apps")
    apps = []
    for item in value:
        if not isinstance(item, dict):
            raise BadMessage("bad app")
        package = item.get("package")
        version_code = item.get("version_code")
        installed_ms = item.get("installed_ms", 0)
        if (
            not isinstance(package, str)
            or not package
            or isinstance(version_code, bool)
            or not isinstance(version_code, int)
            or isinstance(installed_ms, bool)
            or not isinstance(installed_ms, int)
        ):
            raise BadMessage("bad app")
        apps.append(InstalledApp(package, version_code, installed_ms))
    return tuple(apps)


def _line(obj: dict[str, Any]) -> bytes:
    return json.dumps(obj).encode() + b"\n"


def _object(line: bytes) -> dict[str, Any]:
    try:
        obj = json.loads(line)
    except (ValueError, RecursionError) as e:  # UnicodeDecodeError is a ValueError
        raise BadMessage("not JSON") from e
    if not isinstance(obj, dict):
        raise BadMessage("not a JSON object")
    return obj


def _to_json(message: Message | None) -> dict[str, Any] | None:
    if message is None:
        return None
    return json_format.MessageToDict(message, preserving_proto_field_name=True)


def _from_json[M: Message](value: Any, kind: type[M]) -> M:
    if not isinstance(value, dict):
        raise BadMessage(f"{kind.__name__} must be an object")
    try:
        return json_format.ParseDict(value, kind())
    # unknown field names, wrong types: protobuf checks them; deep nesting: ParseDict recurses
    except (json_format.ParseError, RecursionError) as e:
        raise BadMessage(f"bad {kind.__name__}: {e}") from e


def _optional[M: Message](value: Any, kind: type[M]) -> M | None:
    return None if value is None else _from_json(value, kind)


def _request_datagram(value: Any) -> ipc_pb2.Datagram:
    """A datagram a client may send to PCS: not empty, and not a reply."""
    datagram = _from_json(value, ipc_pb2.Datagram)
    if datagram.WhichOneof("request_body") is None:
        raise BadMessage("the datagram has no request in it")
    # Plain proto3 fields, without presence: set means not the default.
    if (
        datagram.WhichOneof("response_body") is not None
        or datagram.response_to
        or datagram.terminal_response
    ):
        raise BadMessage("a reply can't be sent as a request")
    return datagram
