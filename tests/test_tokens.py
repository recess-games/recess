"""Token provider: caching, the 5-minute rule, forced refresh, errors, threads."""

import threading
import time

import pytest

from recess.core.credentials import Credentials
from recess.core.token_endpoint import TokenError, TokenResponse
from recess.core.tokens import REFRESH_MARGIN, SignInRequired, TokenProvider

CREDS = Credentials(email="test@example.com", refresh_token="1//original")
LIFETIME = 3600


class FakeClock:
    def __init__(self, now=1_000_000.0):
        self.now = now

    def __call__(self):
        return self.now

    def advance(self, seconds):
        self.now += seconds


class FakeRefresh:
    """Stands in for token_endpoint.refresh: records calls, returns numbered tokens."""

    def __init__(self, clock, error=None, new_refresh_token=None):
        self.clock = clock
        self.error = error
        self.new_refresh_token = new_refresh_token
        self.calls = []

    def __call__(self, refresh_token):
        self.calls.append(refresh_token)
        if self.error is not None:
            raise self.error
        return TokenResponse(
            access_token=f"access-{len(self.calls)}",
            expires_at=self.clock() + LIFETIME,
            scope="email",
            refresh_token=self.new_refresh_token,
        )


@pytest.fixture
def clock():
    return FakeClock()


@pytest.fixture
def fake(clock):
    return FakeRefresh(clock)


@pytest.fixture
def provider(fake, clock):
    return TokenProvider(CREDS, refresh_fn=fake, clock=clock)


def test_first_call_refreshes_with_stored_refresh_token(provider, fake):
    assert provider.access_token() == "access-1"
    assert fake.calls == ["1//original"]


def test_second_call_uses_cache(provider, fake):
    provider.access_token()
    assert provider.access_token() == "access-1"
    assert len(fake.calls) == 1


def test_still_cached_just_outside_margin(provider, fake, clock):
    provider.access_token()
    clock.advance(LIFETIME - REFRESH_MARGIN - 1)  # 301 s left
    assert provider.access_token() == "access-1"
    assert len(fake.calls) == 1


def test_refreshes_inside_margin(provider, fake, clock):
    provider.access_token()
    clock.advance(LIFETIME - REFRESH_MARGIN + 1)  # 299 s left
    assert provider.access_token() == "access-2"
    assert len(fake.calls) == 2


def test_refreshes_after_expiry(provider, fake, clock):
    provider.access_token()
    clock.advance(LIFETIME + 100)
    assert provider.access_token() == "access-2"


def test_force_always_refreshes(provider, fake):
    assert provider.access_token() == "access-1"
    assert provider.access_token(force=True) == "access-2"
    assert provider.access_token(force=True) == "access-3"
    assert provider.access_token() == "access-3"  # the forced token is cached


def test_invalid_grant_becomes_sign_in_required(clock):
    fake = FakeRefresh(clock, error=TokenError(400, "invalid_grant", "Token has been revoked."))
    provider = TokenProvider(CREDS, refresh_fn=fake, clock=clock)
    with pytest.raises(SignInRequired) as exc:
        provider.access_token()
    assert isinstance(exc.value.__cause__, TokenError)


def test_other_token_errors_pass_through(clock):
    fake = FakeRefresh(clock, error=TokenError(500, "http_error", "boom"))
    provider = TokenProvider(CREDS, refresh_fn=fake, clock=clock)
    with pytest.raises(TokenError) as exc:
        provider.access_token()
    assert not isinstance(exc.value, SignInRequired)


def test_network_errors_pass_through(clock):
    fake = FakeRefresh(clock, error=OSError("network unreachable"))
    provider = TokenProvider(CREDS, refresh_fn=fake, clock=clock)
    with pytest.raises(OSError):
        provider.access_token()


def test_failed_refresh_can_be_retried(clock):
    fake = FakeRefresh(clock, error=OSError("network unreachable"))
    provider = TokenProvider(CREDS, refresh_fn=fake, clock=clock)
    with pytest.raises(OSError):
        provider.access_token()
    fake.error = None
    assert provider.access_token() == "access-2"


def test_rotated_refresh_token_is_used_next_time(clock):
    fake = FakeRefresh(clock, new_refresh_token="1//rotated")
    provider = TokenProvider(CREDS, refresh_fn=fake, clock=clock)
    provider.access_token()
    provider.access_token(force=True)
    assert fake.calls == ["1//original", "1//rotated"]


def test_concurrent_callers_cause_one_refresh(clock):
    class SlowRefresh(FakeRefresh):
        def __call__(self, refresh_token):
            time.sleep(0.05)  # widen the window where a second refresh could sneak in
            return super().__call__(refresh_token)

    fake = SlowRefresh(clock)
    provider = TokenProvider(CREDS, refresh_fn=fake, clock=clock)
    results = []
    start = threading.Barrier(8)

    def worker():
        start.wait()
        results.append(provider.access_token())

    threads = [threading.Thread(target=worker) for _ in range(8)]
    for t in threads:
        t.start()
    for t in threads:
        t.join(timeout=5)

    assert len(fake.calls) == 1
    assert results == ["access-1"] * 8


def test_default_dependencies_are_the_real_ones():
    provider = TokenProvider(CREDS)
    from recess.core.token_endpoint import refresh

    assert provider._refresh_fn is refresh
    assert provider._clock is time.time


def test_a_wider_margin_refreshes_earlier(provider, fake, clock):
    provider.access_token()
    clock.advance(LIFETIME - 500)  # 500 s left
    assert provider.access_token() == "access-1"
    assert provider.access_token(margin=600) == "access-2"
    assert provider.access_token() == "access-2"
