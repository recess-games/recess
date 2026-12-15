"""Which requests get the store headers, which headers, and when hl is added."""

from urllib.parse import parse_qsl, urlsplit

import pytest

from recess.store.headers import is_token_host, should_add_hl, token_headers, with_hl


@pytest.mark.parametrize(
    "host",
    [
        # The bare domains.
        "google.com",
        "youtube.com",
        # Subdomains.
        "play.google.com",
        "apis.google.com",
        "payments.google.com",
        "clients2.google.com",
        # Nested subdomain: the acquire iframe needs the suffix rule.
        "tokenized.play.google.com",
        "www.youtube.com",
        # A sibling of the excluded host is still a token host.
        "other.clients6.google.com",
    ],
)
def test_token_hosts(host):
    assert is_token_host(host)


@pytest.mark.parametrize(
    "host",
    [
        # Excluded: headers break its CORS preflight.
        "signaler-pa.clients6.google.com",
        # Lookalikes: a bare endswith("google.com") would accept these.
        "evilgoogle.com",
        "notyoutube.com",
        "google.com.evil.net",
        "play.google.com.evil.net",
        # Other Google-owned domains are not token hosts.
        "googleapis.com",
        "oauth2.googleapis.com",
        "gstatic.com",
        "www.gstatic.com",
        "google.co.uk",
        # Unrelated and degenerate.
        "example.com",
        "com",
        "",
    ],
)
def test_non_token_hosts(host):
    assert not is_token_host(host)


# --- token_headers -----------------------------------------------------------


def test_token_headers_in_order():
    assert token_headers("ya29.abc", "CgsyNi4x") == [
        (b"authorization", b"Bearer ya29.abc"),
        (b"battlestar-client-context", b"CgsyNi4x"),
    ]


def test_token_headers_signed_out_still_sends_authorization():
    # Sent with an empty value when signed out.
    assert token_headers("", "c")[0] == (b"authorization", b"Bearer ")


def test_token_headers_are_bytes():
    for name, value in token_headers("t", "c"):
        assert isinstance(name, bytes) and isinstance(value, bytes)


def test_token_headers_reject_non_ascii():
    with pytest.raises(UnicodeEncodeError):
        token_headers("tök", "c")


# --- with_hl -----------------------------------------------------------------


@pytest.mark.parametrize(
    ("url", "expected"),
    [
        (
            "https://play.google.com/googleplaygamesfe/",
            "https://play.google.com/googleplaygamesfe/?hl=de",
        ),
        ("https://play.google.com/p?x=1", "https://play.google.com/p?x=1&hl=de"),
        # The fragment stays after the query, where the server never sees it.
        ("https://play.google.com/p?x=1#top", "https://play.google.com/p?x=1&hl=de#top"),
        ("https://play.google.com/p#top", "https://play.google.com/p?hl=de#top"),
        # Lookalike names aren't hl.
        ("https://play.google.com/p?xhl=1&hlx=2", "https://play.google.com/p?xhl=1&hlx=2&hl=de"),
    ],
)
def test_with_hl_adds_lang(url, expected):
    assert with_hl(url, "de") == expected


@pytest.mark.parametrize(
    "url",
    [
        "https://play.google.com/googleplaygamesfe/?hl=en",
        "https://play.google.com/p?x=1&hl=fr",  # an existing hl is respected, not replaced
        "https://play.google.com/p?hl=",  # present but empty still counts
        "https://play.google.com/p?hl",
    ],
)
def test_with_hl_none_when_present(url):
    assert with_hl(url, "de") is None


def test_with_hl_keeps_existing_query_bytes_exactly():
    # The onboarding redirect's continue= is escaped; appending must not re-encode it.
    query = "continue=https%3A%2F%2Fplay.google.com%2Fgoogleplaygamesfe%2F%3Fa%3D1%2B2&x=a+b~"
    url = f"https://play.google.com/googleplaygamesfe/onboarding?{query}"
    assert with_hl(url, "en") == f"{url}&hl=en"


def test_with_hl_is_idempotent():
    # The redirected request comes back through the interceptor: no second redirect.
    once = with_hl("https://play.google.com/googleplaygamesfe/", "en")
    assert once is not None
    assert with_hl(once, "en") is None
    assert parse_qsl(urlsplit(once).query) == [("hl", "en")]


# --- should_add_hl -----------------------------------------------------------


def test_should_add_hl_page_load():
    assert should_add_hl("play.google.com", main_frame=True, method="GET")


@pytest.mark.parametrize(
    ("host", "main_frame", "method"),
    [
        ("play.google.com", False, "GET"),  # XHR, script, iframe...
        ("play.google.com", False, "OPTIONS"),  # CORS preflight: a redirect breaks it
        ("play.google.com", True, "POST"),  # never redirect a form submission
        ("example.com", True, "GET"),  # not a Google page
        ("signaler-pa.clients6.google.com", True, "GET"),  # excluded host
    ],
)
def test_should_add_hl_otherwise_not(host, main_frame, method):
    assert not should_add_hl(host, main_frame, method)
