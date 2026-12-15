"""Shared POST transport: content type pass-through, error shapes, error class."""

import io
import socket
import threading

import pytest

from recess.core import http
from recess.core.http import RequestError, post
from recess.core.token_endpoint import TokenError
from tests.capture import CaptureServer

JSON_TYPE = "application/json; charset=utf-8"


def test_json_content_type_and_body_pass_through():
    server = CaptureServer()
    body = b'{"refresh_token":"1//x","device_type":"windows"}'
    post(server.url, body, JSON_TYPE)
    server.join()
    assert server.head_lines == [
        "POST /token HTTP/1.1",
        f"Content-Type: {JSON_TYPE}",
        f"Host: 127.0.0.1:{server.port}",
        f"Content-Length: {len(body)}",
        "Connection: Keep-Alive",
    ]
    assert server.body == body


def test_success_returns_json_object():
    server = CaptureServer(body=b'{"token": "4/abc"}')
    assert post(server.url, b"{}", JSON_TYPE) == {"token": "4/abc"}
    server.join()


# --- Error shapes ----------------------------------------------------------------


def _fail(status: int, body: bytes) -> RequestError:
    server = CaptureServer(status=status, body=body)
    with pytest.raises(RequestError) as exc:
        post(server.url, b"{}", JSON_TYPE)
    server.join()
    return exc.value


def test_oauth_style_error():
    e = _fail(400, b'{"error": "invalid_grant", "error_description": "Bad Request"}')
    assert (e.status, e.error, e.description) == (400, "invalid_grant", "Bad Request")


def test_google_api_style_error():
    e = _fail(
        403,
        b'{"error": {"code": 403, "message": "Caller lacks permission",'
        b' "status": "PERMISSION_DENIED"}}',
    )
    assert (e.status, e.error, e.description) == (
        403,
        "PERMISSION_DENIED",
        "Caller lacks permission",
    )
    assert str(e) == "PERMISSION_DENIED (HTTP 403): Caller lacks permission"


def test_google_api_style_error_without_status_or_message():
    e = _fail(400, b'{"error": {"code": 400}}')
    assert e.error == "http_error"
    assert e.description == '{"code": 400}'


@pytest.mark.parametrize("value", [b"400", b"true", b'["invalid_grant"]'])
def test_non_string_error_falls_back(value):
    e = _fail(400, b'{"error": ' + value + b"}")
    assert e.error == "http_error"
    assert e.description == ""


def test_non_string_description_is_dropped():
    e = _fail(400, b'{"error": "invalid_request", "error_description": {"x": 1}}')
    assert e.error == "invalid_request"
    assert e.description == ""


def test_missing_error_key():
    e = _fail(500, b'{"message": "boom"}')
    assert (e.status, e.error, e.description) == (500, "http_error", "")


# --- Error class -----------------------------------------------------------------


def test_default_error_class_is_plain_request_error():
    e = _fail(400, b'{"error": "x"}')
    assert type(e) is RequestError
    assert not isinstance(e, TokenError)


@pytest.mark.parametrize(
    ("status", "body"),
    [
        (400, b'{"error": "invalid_grant"}'),  # error response
        (502, b"<html>bad gateway</html>"),  # non-JSON
        (200, b"[1, 2]"),  # JSON, not an object
    ],
)
def test_custom_error_class_used_for_every_failure(status, body):
    server = CaptureServer(status=status, body=body)
    with pytest.raises(TokenError) as exc:
        post(server.url, b"{}", JSON_TYPE, error=TokenError)
    server.join()
    assert isinstance(exc.value, RequestError)


# --- RECESS_HTTP_DEBUG --------------------------------------------------------


def _send(capsys) -> tuple[bytes, str]:
    server = CaptureServer()
    post(server.url, b'{"a":"1"}', JSON_TYPE)
    server.join()
    return server.raw, capsys.readouterr().out


def test_debug_off_prints_nothing(monkeypatch, capsys):
    monkeypatch.delenv("RECESS_HTTP_DEBUG", raising=False)
    _, out = _send(capsys)
    assert out == ""


def test_debug_on_dumps_request_without_changing_it(monkeypatch, capsys):
    monkeypatch.delenv("RECESS_HTTP_DEBUG", raising=False)
    quiet_raw, _ = _send(capsys)

    monkeypatch.setenv("RECESS_HTTP_DEBUG", "1")
    loud_raw, out = _send(capsys)

    assert "send: b'POST /token HTTP/1.1\\r\\nContent-Type: " in out
    # Same bytes on the wire except the port, which differs per server.
    assert _without_host(loud_raw) == _without_host(quiet_raw)


def _without_host(raw: bytes) -> bytes:
    return b"\r\n".join(line for line in raw.split(b"\r\n") if not line.startswith(b"Host:"))


@pytest.mark.parametrize("call", ["post", "download"])
def test_a_garbled_reply_is_a_network_failure(call):
    """Callers retry or report OSError; http.client's own errors aren't one."""
    with socket.create_server(("127.0.0.1", 0)) as listener:

        def serve():
            conn, _ = listener.accept()
            with conn:
                conn.recv(65536)
                conn.sendall(b"nonsense\r\n\r\n")

        threading.Thread(target=serve, daemon=True).start()
        url = f"http://127.0.0.1:{listener.getsockname()[1]}/"
        with pytest.raises(ConnectionError, match="bad HTTP reply"):
            if call == "post":
                http.post(url, b"", "text/plain")
            else:
                http.download(url, io.BytesIO())
