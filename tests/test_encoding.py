"""Encoders must match the official client's .NET output byte for byte."""

import pytest

from recess.core.encoding import (
    b64url,
    b64url_decode,
    form_urlencode,
    form_urlencode_value,
    json_compact,
    webutility_urlencode,
)

# One string that hits every difference between the two .NET encoders.
EDGE = "a b~!*()'é+"


# --- URL-safe base64, no padding ---------------------------------------------


def test_b64url_substitutes_and_strips_padding():
    # Standard base64 of these bytes is "+/8=".
    assert b64url(b"\xfb\xff") == "-_8"


def test_b64url_empty():
    assert b64url(b"") == ""


@pytest.mark.parametrize(
    ("n_bytes", "n_chars"),
    [
        (22, 30),  # state
        (75, 100),  # code_verifier
        (32, 43),  # code_challenge (SHA-256 digest)
    ],
)
def test_b64url_lengths(n_bytes, n_chars):
    out = b64url(bytes(range(n_bytes)))
    assert len(out) == n_chars
    assert "=" not in out


# --- URL-safe base64 decoding ------------------------------------------------


def test_b64url_decode_known_value():
    assert b64url_decode("-_8") == b"\xfb\xff"


def test_b64url_decode_accepts_padding():
    assert b64url_decode("-_8=") == b"\xfb\xff"


@pytest.mark.parametrize("n_bytes", range(10))  # covers 0, 1 and 2 missing '='
def test_b64url_round_trip(n_bytes):
    data = bytes(range(250, 250 - n_bytes, -1))
    assert b64url_decode(b64url(data)) == data


def test_b64url_decode_jwt_payload():
    # {"email":"a@b.c"} as it appears in a JWT, without padding.
    assert b64url_decode("eyJlbWFpbCI6ImFAYi5jIn0") == b'{"email":"a@b.c"}'


@pytest.mark.parametrize("bad", ["+/8", "ab cd", "ab.cd", "é"])
def test_b64url_decode_rejects_other_alphabets(bad):
    with pytest.raises(ValueError):
        b64url_decode(bad)


def test_b64url_decode_rejects_impossible_length():
    with pytest.raises(ValueError):
        b64url_decode("abcde")  # 5 chars: 1 left over is never valid


# --- .NET WebUtility.UrlEncode -----------------------------------------------


def test_webutility_edge_cases():
    assert webutility_urlencode(EDGE) == "a+b%7E!*()%27%C3%A9%2B"


def test_webutility_encodes_tilde():
    # urllib's quote() would leave this alone; .NET doesn't.
    assert webutility_urlencode("~") == "%7E"


def test_webutility_keeps_its_safe_set():
    safe = "ABCXYZabcxyz0189-_.!*()"
    assert webutility_urlencode(safe) == safe


def test_webutility_uppercase_hex():
    assert webutility_urlencode("\n") == "%0A"


# --- .NET FormUrlEncodedContent ----------------------------------------------


def test_form_value_edge_cases():
    assert form_urlencode_value(EDGE) == "a+b~%21%2A%28%29%27%C3%A9%2B"


def test_form_value_encodes_bang_star_parens():
    assert form_urlencode_value("!*()") == "%21%2A%28%29"


def test_form_value_keeps_rfc3986_unreserved():
    safe = "ABCXYZabcxyz0189-._~"
    assert form_urlencode_value(safe) == safe


def test_form_value_refresh_token_slashes():
    # Google refresh tokens start with "1//".
    assert form_urlencode_value("1//0abc/def") == "1%2F%2F0abc%2Fdef"


def test_form_body_keeps_pair_order():
    body = form_urlencode(
        [
            ("grant_type", "refresh_token"),
            ("client_id", "id.apps.googleusercontent.com"),
            ("scope", "email https://www.googleapis.com/auth/games_lite"),
        ]
    )
    assert body == (
        "grant_type=refresh_token"
        "&client_id=id.apps.googleusercontent.com"
        "&scope=email+https%3A%2F%2Fwww.googleapis.com%2Fauth%2Fgames_lite"
    )


# --- Inputs both encoders agree on -------------------------------------------


@pytest.mark.parametrize("encode", [webutility_urlencode, form_urlencode_value])
@pytest.mark.parametrize(
    ("value", "expected"),
    [
        ("http://localhost:54321", "http%3A%2F%2Flocalhost%3A54321"),
        (
            "email https://www.googleapis.com/auth/games_lite",
            "email+https%3A%2F%2Fwww.googleapis.com%2Fauth%2Fgames_lite",
        ),
        ("é", "%C3%A9"),  # UTF-8 bytes, not the code point (%E9)
        ("", ""),
    ],
)
def test_shared_behaviour(encode, value, expected):
    assert encode(value) == expected


# --- Compact JSON (tokenbootstrap body) --------------------------------------


def test_json_compact_has_no_whitespace():
    assert json_compact([("a", "1"), ("b", "x y")]) == '{"a":"1","b":"x y"}'


def test_json_compact_keeps_given_order():
    assert json_compact([("z", "1"), ("a", "2")]) == '{"z":"1","a":"2"}'


def test_json_compact_does_not_escape_slashes():
    # Refresh tokens start with "1//"; they must go out unchanged.
    assert json_compact([("t", "1//0g")]) == '{"t":"1//0g"}'


def test_json_compact_escapes_quotes_and_backslashes():
    assert json_compact([("k", 'a"b\\c')]) == r'{"k":"a\"b\\c"}'


def test_json_compact_is_ascii():
    out = json_compact([("k", "é")])
    assert out == r'{"k":"\u00e9"}'
    out.encode("ascii")


def test_json_compact_empty():
    assert json_compact([]) == "{}"
