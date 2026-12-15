"""Encoders that reproduce the official client's output byte for byte."""

import base64
import json
from urllib.parse import quote


def b64url(data: bytes) -> str:
    """URL-safe base64 without padding: '+' -> '-', '/' -> '_', '=' stripped."""
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode("ascii")


_B64URL_ALPHABET = frozenset("ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_")


def b64url_decode(text: str) -> bytes:
    """Inverse of b64url: accepts input with or without '=' padding.

    Strict: raises ValueError on characters outside the URL-safe alphabet
    (including standard base64's '+' and '/') and on impossible lengths.
    """
    unpadded = text.rstrip("=")
    if not set(unpadded) <= _B64URL_ALPHABET:
        raise ValueError("not URL-safe base64")
    if len(unpadded) % 4 == 1:
        raise ValueError("invalid URL-safe base64 length")
    return base64.urlsafe_b64decode(unpadded + "=" * (-len(unpadded) % 4))


# .NET WebUtility.UrlEncode leaves these bytes alone; everything else is %XX.
_WEBUTILITY_SAFE = frozenset(
    b"ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_.!*()"
)


def webutility_urlencode(value: str) -> str:
    """.NET WebUtility.UrlEncode: space -> '+', uppercase hex, '!*()' kept, '~' encoded.

    Written as a byte loop because urllib's quote() always treats '~' as safe,
    while .NET encodes it as %7E.
    """
    out = []
    for byte in value.encode("utf-8"):
        if byte in _WEBUTILITY_SAFE:
            out.append(chr(byte))
        elif byte == 0x20:
            out.append("+")
        else:
            out.append(f"%{byte:02X}")
    return "".join(out)


def form_urlencode_value(value: str) -> str:
    """.NET FormUrlEncodedContent for one key or value.

    Uri.EscapeDataString (RFC 3986: only A-Z a-z 0-9 - . _ ~ kept, uppercase hex),
    then '%20' -> '+'. With safe="" urllib's quote() matches that set exactly.
    """
    return quote(value, safe="").replace("%20", "+")


def form_urlencode(pairs: list[tuple[str, str]]) -> str:
    """Encode ordered (key, value) pairs as a form body. A list, so the order is explicit."""
    return "&".join(f"{form_urlencode_value(k)}={form_urlencode_value(v)}" for k, v in pairs)


def json_compact(pairs: list[tuple[str, str]]) -> str:
    """Encode ordered (key, value) pairs as compact JSON: {"a":"1","b":"2"}."""
    return json.dumps(dict(pairs), separators=(",", ":"))
