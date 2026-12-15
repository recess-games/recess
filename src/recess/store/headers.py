"""Which requests get the store's headers, and which headers."""

from urllib.parse import parse_qsl, urlsplit, urlunsplit

from recess import constants


def is_token_host(host: str) -> bool:
    if host in constants.TOKEN_HOST_EXCLUDED:
        return False

    return any(
        host == domain or host.endswith(f".{domain}") for domain in constants.TOKEN_HOST_DOMAINS
    )


def token_headers(access_token: str, context: str) -> list[tuple[bytes, bytes]]:
    """The headers added to requests to token hosts, in order."""
    return [
        (b"authorization", f"Bearer {access_token}".encode("ascii")),
        (b"battlestar-client-context", context.encode("ascii")),
    ]


def with_hl(url: str, lang: str) -> str | None:
    """The URL with hl=<lang> added, or None if it already has an hl."""
    uri = urlsplit(url)

    if any(key == "hl" for key, _ in parse_qsl(uri.query, keep_blank_values=True)):
        return None

    query = f"hl={lang}" if uri.query == "" else uri.query + f"&hl={lang}"
    return urlunsplit(uri._replace(query=query))


def should_add_hl(host: str, main_frame: bool, method: str) -> bool:
    """Page loads only: never XHRs or preflights."""
    return main_frame and method == "GET" and is_token_host(host)
