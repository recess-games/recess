"""Token endpoint transport: exact headers, error handling."""

import dataclasses
import json

import pytest

from recess import constants
from recess.core.http import MalformedUrlError, RequestError
from recess.core.token_endpoint import (
    TokenError,
    TokenResponse,
    _post_form,
    code_exchange_body,
    exchange_code,
    refresh,
    refresh_body,
)
from tests.capture import CaptureServer

# The 8 token scopes, form-encoded and space-joined: no flexible-api.
TOKEN_SCOPES_ENCODED = (
    "email"
    "+https%3A%2F%2Fwww.googleapis.com%2Fauth%2Fgames_lite"
    "+https%3A%2F%2Fwww.googleapis.com%2Fauth%2Fexperimentsandconfigs"
    "+https%3A%2F%2Fwww.googleapis.com%2Fauth%2Fgoogleplay"
    "+https%3A%2F%2Fwww.googleapis.com%2Fauth%2Fgames.firstparty"
    "+https%3A%2F%2Fwww.googleapis.com%2Fauth%2Fsupportcontent"
    "+https%3A%2F%2Fwww.googleapis.com%2Fauth%2Fclient_channel"
    "+https%3A%2F%2Fwww.googleapis.com%2Fauth%2Fcases"
)


# --- Request on the wire -----------------------------------------------------


def test_exact_headers_in_order():
    server = CaptureServer()
    body = "grant_type=refresh_token&refresh_token=1%2F%2Fabc"
    _post_form(body, url=server.url)
    server.join()
    assert server.head_lines == [
        "POST /token HTTP/1.1",
        "Content-Type: application/x-www-form-urlencoded",
        f"Host: 127.0.0.1:{server.port}",
        f"Content-Length: {len(body)}",
        "Connection: Keep-Alive",
    ]


def test_body_sent_verbatim():
    server = CaptureServer()
    body = "a=1&b=x+y&c=%2F"
    _post_form(body, url=server.url)
    server.join()
    assert server.body == body.encode()


def test_url_without_path_uses_slash():
    server = CaptureServer()
    _post_form("a=1", url=f"http://127.0.0.1:{server.port}")
    server.join()
    assert server.head_lines[0] == "POST / HTTP/1.1"


# --- Responses ---------------------------------------------------------------


def test_success_returns_json():
    server = CaptureServer(body=b'{"access_token": "ya29.x", "expires_in": 3599}')
    data = _post_form("a=1", url=server.url)
    server.join()
    assert data == {"access_token": "ya29.x", "expires_in": 3599}


def test_google_error_becomes_token_error():
    server = CaptureServer(
        status=400,
        body=b'{"error": "invalid_grant", "error_description": "Bad Request"}',
    )
    with pytest.raises(TokenError) as exc:
        _post_form("a=1", url=server.url)
    server.join()
    assert exc.value.status == 400
    assert exc.value.error == "invalid_grant"
    assert exc.value.description == "Bad Request"
    assert str(exc.value) == "invalid_grant (HTTP 400): Bad Request"


def test_error_without_description():
    server = CaptureServer(status=401, body=b'{"error": "invalid_client"}')
    with pytest.raises(TokenError) as exc:
        _post_form("a=1", url=server.url)
    server.join()
    assert exc.value.error == "invalid_client"
    assert exc.value.description == ""
    assert str(exc.value) == "invalid_client (HTTP 401)"


def test_non_json_body():
    html = b"<html>" + b"x" * 500 + b"</html>"
    server = CaptureServer(status=502, body=html, content_type=b"text/html")
    with pytest.raises(TokenError) as exc:
        _post_form("a=1", url=server.url)
    server.join()
    assert exc.value.status == 502
    assert exc.value.error == "http_error"
    assert exc.value.description == html[:200].decode()


def test_json_that_is_not_an_object():
    server = CaptureServer(status=200, body=b'["not", "an", "object"]')
    with pytest.raises(TokenError) as exc:
        _post_form("a=1", url=server.url)
    server.join()
    assert exc.value.error == "http_error"


def test_error_status_with_json_but_no_error_key():
    server = CaptureServer(status=500, body=b'{"message": "boom"}')
    with pytest.raises(TokenError) as exc:
        _post_form("a=1", url=server.url)
    server.join()
    assert exc.value.status == 500
    assert exc.value.error == "http_error"


# --- URL validation ----------------------------------------------------------


@pytest.mark.parametrize(
    "url",
    [
        "ftp://127.0.0.1/token",  # unsupported scheme
        "htps://oauth2.googleapis.com/token",  # typo must not fall back to plain HTTP
        "oauth2.googleapis.com/token",  # no scheme, no host
        "https:///token",  # no host
    ],
)
def test_bad_urls_are_rejected(url):
    with pytest.raises(MalformedUrlError):
        _post_form("a=1", url=url)


# --- Body builders -----------------------------------------------------------


def body_pairs(body: str) -> list[tuple[str, str]]:
    return [(key, value) for key, _, value in (part.partition("=") for part in body.split("&"))]


def test_code_exchange_body_exact():
    body = code_exchange_body("4/0AbC-d_e", "http://localhost:54321", "VERIFIER-_~")
    assert body == (
        "grant_type=authorization_code"
        f"&client_id={constants.OAUTH_CLIENT_ID}"
        f"&client_secret={constants.OAUTH_CLIENT_SECRET}"
        "&code=4%2F0AbC-d_e"
        f"&scope={TOKEN_SCOPES_ENCODED}"
        "&redirect_uri=http%3A%2F%2Flocalhost%3A54321"
        "&code_verifier=VERIFIER-_~"
    )


def test_code_exchange_body_field_order():
    keys = [k for k, _ in body_pairs(code_exchange_body("c", "http://localhost:1", "v"))]
    assert keys == [
        "grant_type",
        "client_id",
        "client_secret",
        "code",
        "scope",
        "redirect_uri",
        "code_verifier",
    ]


def test_refresh_body_exact():
    body = refresh_body("1//0abc-DEF_ghi")
    assert body == (
        "grant_type=refresh_token"
        f"&client_id={constants.OAUTH_CLIENT_ID}"
        f"&client_secret={constants.OAUTH_CLIENT_SECRET}"
        f"&scope={TOKEN_SCOPES_ENCODED}"
        "&refresh_token=1%2F%2F0abc-DEF_ghi"
    )


def test_refresh_body_field_order():
    keys = [k for k, _ in body_pairs(refresh_body("r"))]
    assert keys == [
        "grant_type",
        "client_id",
        "client_secret",
        "scope",
        "refresh_token",
    ]


@pytest.mark.parametrize(
    "body",
    [
        code_exchange_body("c", "http://localhost:1", "v"),
        refresh_body("r"),
    ],
)
def test_token_requests_never_ask_for_flexible_api(body):
    assert "flexible-api" not in body


# --- TokenResponse -----------------------------------------------------------

CODE_EXCHANGE_REPLY = {
    "access_token": "ya29.a0Ad",
    "expires_in": 3599,
    "refresh_token": "1//0g-refresh",
    "scope": "email https://www.googleapis.com/auth/games_lite",
    "token_type": "Bearer",
    "id_token": "eyJhbGciOi.payload.sig",
}


def test_from_json_full_code_exchange_reply():
    tokens = TokenResponse.from_json(CODE_EXCHANGE_REPLY, now=1000.0)
    assert tokens == TokenResponse(
        access_token="ya29.a0Ad",
        expires_at=1000.0 + 3599,
        scope="email https://www.googleapis.com/auth/games_lite",
        refresh_token="1//0g-refresh",
        id_token="eyJhbGciOi.payload.sig",
    )


def test_from_json_refresh_reply_without_optional_fields():
    reply = {"access_token": "ya29.new", "expires_in": 3599, "scope": "email"}
    tokens = TokenResponse.from_json(reply, now=0.0)
    assert tokens.refresh_token is None
    assert tokens.id_token is None


def test_from_json_uses_current_time_by_default(monkeypatch):
    monkeypatch.setattr("recess.core.token_endpoint.time.time", lambda: 5000.0)
    tokens = TokenResponse.from_json(CODE_EXCHANGE_REPLY)
    assert tokens.expires_at == 5000.0 + 3599


@pytest.mark.parametrize("missing", ["access_token", "expires_in", "scope"])
def test_from_json_missing_required_field(missing):
    reply = {k: v for k, v in CODE_EXCHANGE_REPLY.items() if k != missing}
    with pytest.raises(TokenError) as exc:
        TokenResponse.from_json(reply, now=0.0)
    assert exc.value.status == 200
    assert exc.value.error == "malformed_response"
    assert missing in exc.value.description


def test_from_json_reports_every_missing_field():
    with pytest.raises(TokenError) as exc:
        TokenResponse.from_json({"token_type": "Bearer"}, now=0.0)
    for key in ("access_token", "expires_in", "scope"):
        assert key in exc.value.description


def test_token_response_is_frozen():
    tokens = TokenResponse.from_json(CODE_EXCHANGE_REPLY, now=0.0)
    with pytest.raises(dataclasses.FrozenInstanceError):
        tokens.access_token = "other"  # pyright: ignore[reportAttributeAccessIssue]


# --- exchange_code end to end ------------------------------------------------


def test_exchange_code_sends_body_and_parses_reply():
    server = CaptureServer(body=json.dumps(CODE_EXCHANGE_REPLY).encode())
    tokens = exchange_code("4/0Ab", "http://localhost:54321", "VERIFIER", url=server.url)
    server.join()
    assert server.body == code_exchange_body("4/0Ab", "http://localhost:54321", "VERIFIER").encode()
    assert tokens.access_token == "ya29.a0Ad"
    assert tokens.refresh_token == "1//0g-refresh"


def test_exchange_code_invalid_grant():
    server = CaptureServer(
        status=400,
        body=b'{"error": "invalid_grant", "error_description": "Bad Request"}',
    )
    with pytest.raises(TokenError) as exc:
        exchange_code("expired", "http://localhost:1", "v", url=server.url)
    server.join()
    assert exc.value.error == "invalid_grant"


# --- refresh end to end ------------------------------------------------------


def test_refresh_sends_body_and_parses_reply():
    reply = {
        "access_token": "ya29.new",
        "expires_in": 3599,
        "scope": "email",
        "token_type": "Bearer",
    }
    server = CaptureServer(body=json.dumps(reply).encode())
    tokens = refresh("1//0g-refresh", url=server.url)
    server.join()
    assert server.body == refresh_body("1//0g-refresh").encode()
    assert tokens.access_token == "ya29.new"
    assert tokens.refresh_token is None  # Google doesn't resend it on refresh


def test_refresh_uses_exact_headers():
    reply = {"access_token": "a", "expires_in": 1, "scope": "email"}
    server = CaptureServer(body=json.dumps(reply).encode())
    refresh("r", url=server.url)
    server.join()
    assert server.head_lines[1:] == [
        "Content-Type: application/x-www-form-urlencoded",
        f"Host: 127.0.0.1:{server.port}",
        f"Content-Length: {len(refresh_body('r'))}",
        "Connection: Keep-Alive",
    ]


def test_refresh_revoked_token_is_invalid_grant():
    server = CaptureServer(
        status=400,
        body=b'{"error": "invalid_grant", "error_description": "Token has been expired or revoked."}',
    )
    with pytest.raises(TokenError) as exc:
        refresh("revoked", url=server.url)
    server.join()
    assert exc.value.error == "invalid_grant"
    assert "revoked" in exc.value.description


def test_token_errors_are_request_errors():
    server = CaptureServer(status=400, body=b'{"error": "invalid_grant"}')
    with pytest.raises(RequestError) as exc:
        refresh("1//x", url=server.url)
    server.join()
    assert isinstance(exc.value, TokenError)
