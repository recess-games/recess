"""Token provider: hands out access tokens, refreshing them before they expire."""

import threading
import time
from collections.abc import Callable

from recess.core.credentials import Credentials
from recess.core.token_endpoint import TokenError, TokenResponse, refresh

# Refresh when less than this many seconds of validity remain.
REFRESH_MARGIN = 300


class SignInRequired(Exception):
    """The refresh token no longer works (revoked or expired): the user must log in again."""


class TokenProvider:
    def __init__(
        self,
        creds: Credentials,
        *,
        refresh_fn: Callable[[str], TokenResponse] = refresh,
        clock: Callable[[], float] = time.time,
    ):
        self._refresh_token = creds.refresh_token
        self._refresh_fn = refresh_fn
        self._clock = clock
        self._current: TokenResponse | None = None
        self._lock = threading.Lock()

    def access_token(self, force: bool = False, margin: float = REFRESH_MARGIN) -> str:
        """A token valid for at least `margin` seconds. force=True always refreshes.

        Raises SignInRequired if Google rejects the refresh token, TokenError for other
        token endpoint errors, and OSError for network failures.
        """
        with self._lock:  # one refresh at a time; waiting threads then reuse its result
            current = self._current
            if force or current is None or self._expiring(current, margin):
                current = self._current = self._do_refresh()
            return current.access_token

    def _expiring(self, tokens: TokenResponse, margin: float) -> bool:
        return tokens.expires_at - self._clock() < margin

    def _do_refresh(self) -> TokenResponse:
        try:
            tokens = self._refresh_fn(self._refresh_token)
        except TokenError as e:
            if e.error == "invalid_grant":
                raise SignInRequired("Sign-in expired or was revoked; log in again") from e
            raise
        if tokens.refresh_token is not None:
            # If Google ever rotates the refresh token, use the new one (not persisted).
            self._refresh_token = tokens.refresh_token
        return tokens
