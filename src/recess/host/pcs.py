"""PCS's two connections. PCS dials 10.0.2.2, which setup's nft rule redirects to this machine's
waydroid0 address. We write on PCS_RECV_PORT and read on PCS_SEND_PORT.
"""

import fcntl
import logging
import socket
import struct
import threading
from collections.abc import Callable

from google.protobuf.message import DecodeError

from recess import constants
from recess.proto.defs.play.games.battlestar.service.v1.proto import ipc_pb2

log = logging.getLogger(__name__)

BRIDGE = "waydroid0"
SIOCGIFADDR = 0x8915

# A stopped container can leave the sockets looking open: notice within ~10 s (4 + 3 x 2).
KEEPALIVE_IDLE = 4
KEEPALIVE_INTERVAL = 2
KEEPALIVE_COUNT = 3

# A length beyond this means the stream is out of step (or isn't PCS): drop the connection.
MAX_FRAME = 16 << 20


def bridge_address(interface: str = BRIDGE) -> str:
    """The IPv4 address of Waydroid's bridge. OSError if it doesn't exist or has none
    (Waydroid's container isn't running).
    """

    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
        # struct ifreq: the name (16 bytes), then a sockaddr_in with the address at 20-24
        request = struct.pack("256s", interface.encode()[:15])
        reply = fcntl.ioctl(s.fileno(), SIOCGIFADDR, request)
    return socket.inet_ntoa(reply[20:24])


def _keepalive(conn: socket.socket) -> None:
    conn.setsockopt(socket.SOL_SOCKET, socket.SO_KEEPALIVE, 1)
    conn.setsockopt(socket.IPPROTO_TCP, socket.TCP_KEEPIDLE, KEEPALIVE_IDLE)
    conn.setsockopt(socket.IPPROTO_TCP, socket.TCP_KEEPINTVL, KEEPALIVE_INTERVAL)
    conn.setsockopt(socket.IPPROTO_TCP, socket.TCP_KEEPCNT, KEEPALIVE_COUNT)


class Listener:
    """Accepts connections on one port, for as long as it runs. PCS connects again after
    every restart, so each new connection replaces the previous one: `on_connection` gets
    it, and the old one is closed.
    """

    def __init__(self, address: str, port: int, on_connection: Callable[[socket.socket], None]):
        self.port = port
        self._on_connection = on_connection
        self._conn: socket.socket | None = None
        self._lock = threading.Lock()
        self._sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        # A restarted daemon can bind again while old connections linger in TIME_WAIT.
        self._sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        self._sock.bind((address, port))
        self._sock.listen(1)
        self._thread = threading.Thread(
            target=self._accept_loop, name=f"pcs-accept-{port}", daemon=True
        )

    def start(self) -> None:
        self._thread.start()

    def _accept_loop(self) -> None:
        while True:
            try:
                conn, peer = self._sock.accept()
            except OSError:  # shut down by close()
                return
            _keepalive(conn)
            log.info("port %d: PCS connected from %s", self.port, peer[0])
            with self._lock:
                old, self._conn = self._conn, conn
            self._on_connection(conn)
            if old is not None:
                _close(old)

    def close(self) -> None:
        """Stop accepting and drop the current connection. shutdown() first: close() alone
        doesn't wake a thread blocked in accept().
        """
        _close(self._sock)
        with self._lock:
            conn, self._conn = self._conn, None
        if conn is not None:
            _close(conn)
        if self._thread.is_alive():
            self._thread.join(timeout=5)


def _close(sock: socket.socket) -> None:
    try:
        sock.shutdown(socket.SHUT_RDWR)
    except OSError:  # never connected, or already shut down
        pass
    sock.close()


class PcsLink:
    """Both of PCS's connections. `connected` once each port has one."""

    def __init__(
        self,
        address: str | None = None,
        on_datagram: Callable[[ipc_pb2.Datagram], None] | None = None,
        on_disconnect: Callable[[], None] | None = None,
    ):
        address = address or bridge_address()
        self._lock = threading.Lock()
        self._writer: socket.socket | None = None  # port 50050: we write, PCS reads
        self._reader: socket.socket | None = None  # port 50051: PCS writes, we read
        self._on_datagram = on_datagram or (lambda datagram: None)
        self._on_disconnect = on_disconnect or (lambda: None)
        self._send_lock = threading.Lock()
        first = Listener(address, constants.PCS_RECV_PORT, self._writer_connected)
        try:
            second = Listener(address, constants.PCS_SEND_PORT, self._reader_connected)
        except OSError:
            first.close()
            raise
        self._listeners = [first, second]

    def start(self) -> None:
        for listener in self._listeners:
            listener.start()

    def close(self) -> None:
        for listener in self._listeners:
            listener.close()
        self._disconnected()

    @property
    def connected(self) -> bool:
        with self._lock:
            return self._writer is not None and self._reader is not None

    def _disconnected(self, ended: socket.socket | None = None) -> None:
        """PCS went away: both connections end together."""
        with self._lock:
            if ended is not None and ended is not self._reader and ended is not self._writer:
                return  # an old connection, already replaced
            writer, reader = self._writer, self._reader
            self._writer = self._reader = None
        for sock in (writer, reader):
            if sock is not None:
                _close(sock)
        if writer is not None or reader is not None:  # there was a connection to lose
            self._on_disconnect()

    def _writer_connected(self, conn: socket.socket) -> None:
        with self._lock:
            self._writer = conn

    def _reader_connected(self, conn: socket.socket) -> None:
        with self._lock:
            self._reader = conn
        threading.Thread(
            target=self._read_loop, args=(conn,), name="pcs-reader", daemon=True
        ).start()

    def _read_loop(self, conn: socket.socket) -> None:
        """Reads PCS's datagrams from `conn` until it ends, then reports that it ended."""
        try:
            while True:
                payload = read_frame(conn)
                try:
                    datagram = ipc_pb2.Datagram.FromString(payload)
                except DecodeError:
                    # The length kept us in step: skip this frame, keep reading.
                    log.warning("undecodable datagram (%d bytes)", len(payload))
                    continue
                try:
                    self._on_datagram(datagram)
                except Exception:
                    # A handler bug mustn't drop PCS: it never reconnects on its own.
                    log.exception("handling a datagram failed")
        except Disconnected as e:
            log.info("PCS disconnected: %s", e)
        except OSError as e:  # reset, keepalive timeout, or closed by us
            log.info("PCS connection lost: %s", e)
        finally:
            self._disconnected(conn)

    def send(self, datagram: ipc_pb2.Datagram) -> None:
        """Send one datagram to PCS. Disconnected if PCS isn't connected or the write fails."""
        data = frame(datagram)
        with self._lock:
            writer = self._writer
        if writer is None:
            raise Disconnected("PCS isn't connected")
        try:
            with self._send_lock:  # whole frames: never interleave two senders
                writer.sendall(data)
        except OSError as e:
            self._disconnected(writer)
            raise Disconnected(f"sending to PCS failed: {e}") from e


class Disconnected(Exception):
    """PCS's connection ended, or there is none."""


def _recv_exact(conn: socket.socket, n: int) -> bytes:
    """Exactly n bytes: recv() may return fewer. Disconnected when PCS closes the stream."""
    chunks = []
    while n:
        chunk = conn.recv(min(n, 1 << 16))
        if not chunk:  # orderly close
            raise Disconnected("PCS closed the connection")
        chunks.append(chunk)
        n -= len(chunk)
    return b"".join(chunks)


def read_frame(conn: socket.socket) -> bytes:
    """One frame's payload: a 4-byte big-endian length, then that many bytes."""
    length = int.from_bytes(_recv_exact(conn, 4), "big")
    if length > MAX_FRAME:
        raise Disconnected(f"frame of {length} bytes: stream out of step")
    return _recv_exact(conn, length)


def frame(datagram: ipc_pb2.Datagram) -> bytes:
    """A datagram as it goes on the wire."""
    payload = datagram.SerializeToString()
    return len(payload).to_bytes(4, "big") + payload
