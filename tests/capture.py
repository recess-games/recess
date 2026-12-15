"""Raw-socket HTTP server for transport tests: records one request, sends a canned reply."""

import socket
import threading


class CaptureServer:
    """Accepts one connection, records the raw request, sends a canned response."""

    def __init__(self, status=200, body=b"{}", content_type=b"application/json"):
        self._sock = socket.socket()
        self._sock.bind(("127.0.0.1", 0))
        self._sock.listen(1)
        self._sock.settimeout(5)  # never block a test run forever
        self.port = self._sock.getsockname()[1]
        self.raw = b""
        self._response = b"HTTP/1.1 %d X\r\nContent-Type: %s\r\nContent-Length: %d\r\n\r\n%s" % (
            status,
            content_type,
            len(body),
            body,
        )
        self._thread = threading.Thread(target=self._serve, daemon=True)
        self._thread.start()

    @property
    def url(self):
        return f"http://127.0.0.1:{self.port}/token"

    def _serve(self):
        try:
            conn, _ = self._sock.accept()
        except TimeoutError:  # client never connected; the test reports why
            self._sock.close()
            return
        with conn:
            while b"\r\n\r\n" not in self.raw:
                self.raw += conn.recv(4096)
            head, _, rest = self.raw.partition(b"\r\n\r\n")
            length = next(
                int(line.split(b":", 1)[1])
                for line in head.split(b"\r\n")
                if line.lower().startswith(b"content-length:")
            )
            while len(rest) < length:
                rest += conn.recv(4096)
            self.raw = head + b"\r\n\r\n" + rest
            conn.sendall(self._response)
        self._sock.close()

    def join(self):
        self._thread.join(timeout=5)
        return self

    @property
    def head_lines(self):
        return self.raw.partition(b"\r\n\r\n")[0].decode().split("\r\n")

    @property
    def body(self):
        return self.raw.partition(b"\r\n\r\n")[2]
