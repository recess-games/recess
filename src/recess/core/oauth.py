"""OAuth sign-in: loopback flow with PKCE."""

import hashlib
import secrets
import time
import uuid
from dataclasses import dataclass
from http.server import BaseHTTPRequestHandler, HTTPServer
from typing import cast
from urllib.parse import parse_qs, urlsplit

from recess import constants
from recess.core.encoding import b64url, webutility_urlencode


def pkce_challenge(verifier: str) -> str:
    """S256 challenge: base64url(SHA-256(verifier as ASCII)), no padding."""
    return b64url(hashlib.sha256(verifier.encode("ascii")).digest())


@dataclass(frozen=True, kw_only=True)
class LoginSession:
    """Values for one sign-in attempt."""

    state: str
    verifier: str
    device_id: str
    port: int

    @classmethod
    def create(cls, port: int) -> "LoginSession":
        return cls(
            state=b64url(secrets.token_bytes(22)),
            verifier=b64url(secrets.token_bytes(75)),
            device_id=f"BSTAR-{uuid.uuid4()}",
            port=port,
        )

    @property
    def challenge(self) -> str:
        return pkce_challenge(self.verifier)

    @property
    def redirect_uri(self) -> str:
        # "localhost", even though the listener binds 127.0.0.1.
        return f"http://localhost:{self.port}"


def build_auth_url(session: LoginSession) -> str:
    """The browser sign-in URL, its parameters in the official client's order."""
    scope = constants.OAUTH_TOKEN_SCOPES + (constants.OAUTH_BROWSER_EXTRA_SCOPE,)
    scope = " ".join(scope)
    params = [
        ("response_type", "code"),
        ("prompt", "consent"),
        ("access_type", "offline"),
        ("client_id", constants.OAUTH_CLIENT_ID),
        ("device_type", "windows"),
        ("device_id", session.device_id),
        ("scope", webutility_urlencode(scope)),
        ("redirect_uri", webutility_urlencode(session.redirect_uri)),
        ("code_challenge", session.challenge),
        ("code_challenge_method", "S256"),
        ("state", session.state),
    ]
    query = "&".join(f"{k}={v}" for k, v in params)
    return f"{constants.OAUTH_AUTH_URL}?{query}"


class LoginError(Exception):
    """Sign-in failed: cancelled, state mismatch, or timed out."""


class _RedirectServer(HTTPServer):
    """One-shot server for the OAuth redirect. The handler writes code or error here."""

    expected_state: str = ""
    code: str | None = None
    error: str | None = None


class _RedirectHandler(BaseHTTPRequestHandler):
    # Browsers open spare connections and send nothing on them: don't wait on those.
    timeout = 2

    @property
    def _srv(self) -> _RedirectServer:
        # HTTPServer types self.server as the generic BaseServer; ours is always a _RedirectServer.
        return cast(_RedirectServer, self.server)

    def do_GET(self) -> None:
        query = parse_qs(urlsplit(self.path).query)
        code = query.get("code", [None])[0]
        state = query.get("state", [None])[0]
        error = query.get("error", [None])[0]

        if error is not None:
            self._reply_text(200, "Sign-in was cancelled. You can close this tab.")
            self._srv.error = f"Google returned an error: {error}"
        elif code is None:
            # Stray request (favicon, prefetch): ignore it and keep waiting.
            self._reply_text(404, "Not found.")
        elif state is None or not secrets.compare_digest(state, self._srv.expected_state):
            self._reply_text(400, "Sign-in failed: state mismatch.")
            self._srv.error = "State mismatch in the OAuth redirect"
        else:
            self.send_response(302)
            self.send_header("Location", constants.OAUTH_SUCCESS_URL)
            self.send_header("Content-Length", "0")
            self.end_headers()
            self._srv.code = code

    def _reply_text(self, status: int, text: str) -> None:
        body = text.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format: str, *args) -> None:
        pass  # keep stderr quiet


def open_listener() -> _RedirectServer:
    """Bind 127.0.0.1 on a port the OS picks. Read it from server.server_port.

    Use as a context manager so the socket is always closed.
    """
    return _RedirectServer(("127.0.0.1", 0), _RedirectHandler)


def wait_for_code(server: _RedirectServer, state: str, timeout: float = 300) -> str:
    """Serve requests until the OAuth redirect arrives; return its code.

    Raises LoginError on a Google error, a state mismatch, or after `timeout` seconds.
    """
    server.expected_state = state
    deadline = time.monotonic() + timeout
    while True:
        if server.error is not None:
            raise LoginError(server.error)
        if server.code is not None:
            return server.code
        remaining = deadline - time.monotonic()
        if remaining <= 0:
            raise LoginError("Timed out waiting for the browser to sign in")
        server.timeout = remaining  # limits one handle_request() call
        server.handle_request()
