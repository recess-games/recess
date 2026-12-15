"""Sign-in flow pieces: session values and the browser URL."""

import dataclasses
import re

import pytest

from recess import constants
from recess.core.oauth import LoginSession, build_auth_url, pkce_challenge

SPEC_PARAM_ORDER = [
    "response_type",
    "prompt",
    "access_type",
    "client_id",
    "device_type",
    "device_id",
    "scope",
    "redirect_uri",
    "code_challenge",
    "code_challenge_method",
    "state",
]


@pytest.fixture
def session():
    return LoginSession(state="STATE", verifier="v" * 43, device_id="BSTAR-x", port=54321)


def query_pairs(url: str) -> list[tuple[str, str]]:
    """Split a URL's query into ordered (key, raw value) pairs, without decoding."""
    query = url.split("?", 1)[1]
    return [(key, value) for key, _, value in (part.partition("=") for part in query.split("&"))]


# --- Constants ---------------------------------------------------------------


def test_token_scopes():
    # Guards against a missing comma silently merging two scopes.
    assert len(constants.OAUTH_TOKEN_SCOPES) == 8
    assert constants.OAUTH_TOKEN_SCOPES[0] == "email"
    assert constants.OAUTH_TOKEN_SCOPES[-1] == "https://www.googleapis.com/auth/cases"


def test_flexible_api_not_in_token_scopes():
    assert constants.OAUTH_BROWSER_EXTRA_SCOPE not in constants.OAUTH_TOKEN_SCOPES


# --- PKCE --------------------------------------------------------------------


def test_pkce_challenge_rfc7636_appendix_b():
    verifier = "dBjftJeZ4CVP-mB92K27uhbUJU1p1r_wW1gFWFOEjXk"
    assert pkce_challenge(verifier) == "E9Melhoa2OwvFrEMTJguCHaoeK1t8URWbuGJSstw-cM"


# --- LoginSession ------------------------------------------------------------


def test_create_lengths():
    s = LoginSession.create(port=54321)
    assert len(s.state) == 30
    assert len(s.verifier) == 100
    assert len(s.challenge) == 43


def test_create_device_id_format():
    s = LoginSession.create(port=54321)
    assert re.fullmatch(
        r"BSTAR-[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}",
        s.device_id,
    )


def test_create_is_random_each_time():
    a, b = LoginSession.create(port=1), LoginSession.create(port=1)
    assert a.state != b.state
    assert a.verifier != b.verifier
    assert a.device_id != b.device_id


def test_redirect_uri(session):
    assert session.redirect_uri == "http://localhost:54321"


def test_challenge_follows_verifier(session):
    assert session.challenge == pkce_challenge(session.verifier)


def test_session_is_frozen(session):
    with pytest.raises(dataclasses.FrozenInstanceError):
        session.state = "other"


# --- Browser URL -------------------------------------------------------------


def test_url_base(session):
    assert build_auth_url(session).startswith(constants.OAUTH_AUTH_URL + "?")


def test_url_param_order(session):
    keys = [k for k, _ in query_pairs(build_auth_url(session))]
    assert keys == SPEC_PARAM_ORDER


def test_url_fixed_values(session):
    params = dict(query_pairs(build_auth_url(session)))
    assert params["response_type"] == "code"
    assert params["prompt"] == "consent"
    assert params["access_type"] == "offline"
    assert params["client_id"] == constants.OAUTH_CLIENT_ID
    assert params["device_type"] == "windows"
    assert params["code_challenge_method"] == "S256"


def test_url_session_values(session):
    params = dict(query_pairs(build_auth_url(session)))
    assert params["device_id"] == "BSTAR-x"
    assert params["state"] == "STATE"
    assert params["code_challenge"] == session.challenge


def test_url_redirect_uri_encoded_once(session):
    params = dict(query_pairs(build_auth_url(session)))
    assert params["redirect_uri"] == "http%3A%2F%2Flocalhost%3A54321"


def test_url_scope(session):
    scope = dict(query_pairs(build_auth_url(session)))["scope"]
    assert scope.startswith("email+https%3A%2F%2Fwww.googleapis.com%2Fauth%2Fgames_lite+")
    assert scope.endswith("+https%3A%2F%2Fwww.googleapis.com%2Fauth%2Fflexible-api")
    assert scope.count("+") == 8  # 9 scopes, space-separated
    assert "%25" not in scope  # not double-encoded
