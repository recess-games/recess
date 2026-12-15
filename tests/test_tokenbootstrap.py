"""tokenbootstrap request body."""

import json

import pytest

from recess import constants
from recess.core.http import RequestError
from recess.core.token_endpoint import TokenError
from recess.core.tokenbootstrap import android_auth_code, bootstrap_body
from tests.capture import CaptureServer


def test_body_exact_bytes():
    body = bootstrap_body("1//0gREFRESH", "3954785823461234567")
    assert body == (
        '{"refresh_token":"1//0gREFRESH",'
        '"device_type":"windows",'
        '"device_id":"3954785823461234567",'
        '"client_id":"1070009224336-sdh77n7uot3oc99ais00jmuft6sk2fg9'
        '.apps.googleusercontent.com"}'
    )


def test_body_field_order():
    keys = list(json.loads(bootstrap_body("rt", "1")))
    assert keys == ["refresh_token", "device_type", "device_id", "client_id"]


def test_body_uses_android_client_id_not_oauth_client_id():
    data = json.loads(bootstrap_body("rt", "1"))
    assert data["client_id"] == constants.ANDROID_CLIENT_ID
    assert data["client_id"] != constants.OAUTH_CLIENT_ID


def test_device_id_is_a_json_string():
    # PCS reports a number; the body carries it as a string.
    assert '"device_id":"42"' in bootstrap_body("rt", "42")


# --- The request on the wire ---------------------------------------------------


def test_request_headers_and_body():
    server = CaptureServer(body=b'{"token": "4/0Aauth"}')
    android_auth_code("1//0gREFRESH", "42", url=server.url)
    server.join()
    body = bootstrap_body("1//0gREFRESH", "42").encode()
    assert server.head_lines == [
        "POST /token HTTP/1.1",
        "Content-Type: application/json; charset=utf-8",
        f"Host: 127.0.0.1:{server.port}",
        f"Content-Length: {len(body)}",
        "Connection: Keep-Alive",
    ]
    assert server.body == body


def test_default_url_is_tokenbootstrap_endpoint():
    assert android_auth_code.__defaults__ == (constants.TOKEN_BOOTSTRAP_URL,)


# --- Responses -----------------------------------------------------------------


def test_returns_token():
    server = CaptureServer(body=b'{"token": "4/0Aauth"}')
    assert android_auth_code("rt", "42", url=server.url) == "4/0Aauth"
    server.join()


def test_ignores_extra_fields():
    server = CaptureServer(body=b'{"token": "4/0Aauth", "other": 1}')
    assert android_auth_code("rt", "42", url=server.url) == "4/0Aauth"
    server.join()


@pytest.mark.parametrize(
    ("body", "description"),
    [
        (b"{}", "missing token"),
        (b'{"token": null}', "missing token"),
        (b'{"token": ""}', "empty token"),
        (b'{"token": 123}', "token not a string: 123"),
        (b'{"token": ["4/x"]}', "token not a string: ['4/x']"),
    ],
    ids=["missing", "null", "empty", "number", "list"],
)
def test_bad_token_is_malformed_response(body, description):
    server = CaptureServer(body=body)
    with pytest.raises(RequestError) as exc:
        android_auth_code("rt", "42", url=server.url)
    server.join()
    assert exc.value.status == 200
    assert exc.value.error == "malformed_response"
    assert exc.value.description == description


def test_google_api_error_is_request_error_not_token_error():
    server = CaptureServer(
        status=400,
        body=b'{"error": {"code": 400, "message": "Invalid device", "status": "INVALID_ARGUMENT"}}',
    )
    with pytest.raises(RequestError) as exc:
        android_auth_code("rt", "42", url=server.url)
    server.join()
    assert not isinstance(exc.value, TokenError)
    assert (exc.value.status, exc.value.error, exc.value.description) == (
        400,
        "INVALID_ARGUMENT",
        "Invalid device",
    )


def test_each_call_makes_a_new_request():
    # Auth codes are single use: nothing may be cached between calls.
    first = CaptureServer(body=b'{"token": "4/one"}')
    second = CaptureServer(body=b'{"token": "4/two"}')
    assert android_auth_code("rt", "42", url=first.url) == "4/one"
    assert android_auth_code("rt", "42", url=second.url) == "4/two"
    first.join()
    second.join()
