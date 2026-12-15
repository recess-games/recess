"""Google's OAuth token endpoint: a sign-in code or a refresh token for an access token."""

import time
from dataclasses import dataclass

from recess import constants
from recess.core.encoding import form_urlencode
from recess.core.http import RequestError, post


@dataclass(frozen=True)
class TokenResponse:
    access_token: str
    expires_at: float
    scope: str
    refresh_token: str | None = None
    id_token: str | None = None

    _REQUIRED = ("access_token", "expires_in", "scope")

    @classmethod
    def from_json(cls, data: dict, now: float | None = None) -> "TokenResponse":
        if now is None:
            now = time.time()

        missing = [key for key in cls._REQUIRED if key not in data]
        if missing:
            raise TokenError(200, "malformed_response", f"missing fields {', '.join(missing)}")

        return cls(
            access_token=data["access_token"],
            expires_at=now + data["expires_in"],
            scope=data["scope"],
            refresh_token=data.get("refresh_token"),
            id_token=data.get("id_token"),
        )


def exchange_code(
    code: str, redirect_uri: str, verifier: str, url: str = constants.OAUTH_TOKEN_URL
) -> TokenResponse:
    """Exchange an oauth code for access and refresh tokens."""
    body = code_exchange_body(code, redirect_uri, verifier)
    data = _post_form(body, url)
    return TokenResponse.from_json(data)


def refresh(refresh_token: str, url: str = constants.OAUTH_TOKEN_URL) -> TokenResponse:
    """Refresh an access token using a refresh token."""
    body = refresh_body(refresh_token)
    data = _post_form(body, url)
    return TokenResponse.from_json(data)


def code_exchange_body(code: str, redirect_uri: str, verifier: str) -> str:
    return form_urlencode(
        [
            ("grant_type", "authorization_code"),
            ("client_id", constants.OAUTH_CLIENT_ID),
            ("client_secret", constants.OAUTH_CLIENT_SECRET),
            ("code", code),
            ("scope", " ".join(constants.OAUTH_TOKEN_SCOPES)),
            ("redirect_uri", redirect_uri),
            ("code_verifier", verifier),
        ]
    )


def refresh_body(refresh_token: str) -> str:
    return form_urlencode(
        [
            ("grant_type", "refresh_token"),
            ("client_id", constants.OAUTH_CLIENT_ID),
            ("client_secret", constants.OAUTH_CLIENT_SECRET),
            ("scope", " ".join(constants.OAUTH_TOKEN_SCOPES)),
            ("refresh_token", refresh_token),
        ]
    )


class TokenError(RequestError):
    """The token endpoint refused a request."""


def _post_form(body: str, url: str = constants.OAUTH_TOKEN_URL, timeout: float = 30) -> dict:
    return post(
        url,
        body.encode("ascii"),
        "application/x-www-form-urlencoded",
        timeout=timeout,
        error=TokenError,
    )
