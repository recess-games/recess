"""HTTP on the standard library, which sends headers in the order we give them."""

import http.client
import json
import os
from collections.abc import Callable
from typing import BinaryIO
from urllib.parse import urljoin, urlsplit


class MalformedUrlError(Exception):
    """The provided url is not formatted correctly."""

    def __init__(self, url: str):
        message = url
        super().__init__(message)


class RequestError(Exception):
    """An HTTP request failed."""

    def __init__(self, status: int, error: str, description: str = ""):
        self.status = status
        self.error = error
        self.description = description
        message = f"{error} (HTTP {status})"
        if description:
            message += f": {description}"
        super().__init__(message)


def post(
    url: str,
    body: bytes,
    content_type: str,
    timeout: float = 30,
    error: type[RequestError] = RequestError,
    prefix: bytes = b"",
) -> dict:
    """POST `body` and return the JSON object in the reply. `prefix` is stripped from the reply
    first if present: some Google APIs start JSON with `)]}'`. Raises `error`, or OSError for
    network failures."""
    conn, path = _connect(url, timeout)
    try:
        conn.putrequest("POST", path, skip_host=True, skip_accept_encoding=True)
        conn.putheader("Content-Type", content_type)
        conn.putheader("Host", urlsplit(url).netloc)
        conn.putheader("Content-Length", str(len(body)))
        conn.putheader("Connection", "Keep-Alive")
        conn.endheaders(body)

        resp = conn.getresponse()
        status = resp.status
        raw = resp.read()
        if prefix and raw.startswith(prefix):
            raw = raw[len(prefix) :]
        snippet = raw[:200].decode("utf-8", errors="replace")
        try:
            data = json.loads(raw)
        except ValueError:
            raise error(status, "http_error", description=snippet) from None

        if not isinstance(data, dict):
            raise error(status, "http_error", description=snippet)

        if status != 200:
            http_error, error_desc = _parse_error(data)
            raise error(
                status,
                http_error,
                error_desc,
            )

        return data
    except http.client.HTTPException as e:
        raise ConnectionError(f"bad HTTP reply: {e!r}") from e
    finally:
        conn.close()


def _connect(url: str, timeout: float) -> tuple[http.client.HTTPConnection, str]:
    uri = urlsplit(url)
    if uri.hostname is None or uri.scheme not in ("https", "http"):
        raise MalformedUrlError(url)
    cls = http.client.HTTPSConnection if uri.scheme == "https" else http.client.HTTPConnection
    path = uri.path or "/"
    if uri.query:
        path += "?" + uri.query
    conn = cls(uri.hostname, uri.port, timeout=timeout)
    if os.environ.get("RECESS_HTTP_DEBUG"):
        conn.set_debuglevel(1)
    return conn, path


def download(
    url: str,
    out: BinaryIO,
    on_chunk: Callable[[bytes], None] | None = None,
    timeout: float = 60,
    chunk_size: int = 1 << 20,
    max_redirects: int = 5,
) -> int:
    """GET `url` into `out` in chunks, calling `on_chunk` with each one (hashing, progress).
    Follows redirects. Returns the number of bytes written; raises RequestError unless the reply
    is 200. `timeout` applies to each network read, not to the whole download."""
    for _ in range(max_redirects + 1):
        conn, path = _connect(url, timeout)
        try:
            conn.request("GET", path)
            resp = conn.getresponse()
            if resp.status in (301, 302, 303, 307, 308):
                location = resp.getheader("Location")
                if not location:
                    raise RequestError(resp.status, "redirect_without_location")
                url = urljoin(url, location)
                continue
            if resp.status != 200:
                raise RequestError(resp.status, "http_error", resp.reason)
            written = 0
            while chunk := resp.read(chunk_size):
                out.write(chunk)
                written += len(chunk)
                if on_chunk is not None:
                    on_chunk(chunk)
            return written
        except http.client.HTTPException as e:
            raise ConnectionError(f"bad HTTP reply: {e!r}") from e
        finally:
            conn.close()
    raise RequestError(0, "too_many_redirects", url)


def _parse_error(data: dict) -> tuple[str, str]:
    """(error, description) from any of the formats Google's errors come in."""
    error = data.get("error")
    if error is None:
        return ("http_error", "")

    if isinstance(error, dict):
        return (
            error.get("status", "http_error"),
            error.get("message", json.dumps(error)),
        )

    description = data.get("error_description")
    if not isinstance(description, str):
        description = ""

    if not isinstance(error, str):
        error = "http_error"

    return (error, description)
