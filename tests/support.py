"""Helpers shared by tests: free ports, waiting on a condition, a fake PCS on real local
connections, and fake command-line tools."""

import socket
import sys
import time
from pathlib import Path

from recess.host import pcs
from recess.proto.defs.play.games.battlestar.service.v1.proto import ipc_pb2

TIMEOUT = 5


def free_port() -> int:
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def wait_for(predicate, timeout: float = 10) -> bool:
    """Poll until `predicate()` holds; False if it never did within `timeout` (generous: it
    only runs out when a test is failing)."""
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        if predicate():
            return True
        time.sleep(0.01)
    return False


class FakePcs:
    """PCS's side: reads what the host writes on the recv port, writes on the send port."""

    def __init__(self, recv: int, send: int):
        self.reads = socket.create_connection(("127.0.0.1", recv), timeout=TIMEOUT)
        self.writes = socket.create_connection(("127.0.0.1", send), timeout=TIMEOUT)
        self._n = 0

    def send_raw(self, data: bytes) -> None:
        self.writes.sendall(data)

    def send(self, *datagrams: ipc_pb2.Datagram) -> None:
        """Framed, in one write."""
        self.writes.sendall(b"".join(pcs.frame(d) for d in datagrams))

    def send_body(self, **body) -> None:
        """One datagram of PCS's own with the given body, numbered as PCS numbers them."""
        self._n += 1
        d = ipc_pb2.Datagram(request_id=f"PCS-{self._n}")
        for name, value in body.items():
            getattr(d, name).CopyFrom(value)
        self.send(d)

    def receive(self) -> ipc_pb2.Datagram:
        return ipc_pb2.Datagram.FromString(pcs.read_frame(self.reads))

    def close(self) -> None:
        self.reads.close()
        self.writes.close()


def fake_tool(bin_dir: Path, name: str, body: str) -> Path:
    """An executable `name` running `body` (Python; `args` and `here` are defined)."""
    path = bin_dir / name
    path.write_text(
        f"#!{sys.executable}\n"
        "import sys, os, time, pathlib\n"
        "args = sys.argv[1:]\n"
        f"here = pathlib.Path({str(bin_dir)!r})\n"
        "(here / f'{pathlib.Path(sys.argv[0]).name}.calls').open('a').write(' '.join(args) + '\\n')\n"
        + body
    )
    path.chmod(0o755)
    return path


def calls(bin_dir: Path, name: str) -> list[str]:
    try:
        return (bin_dir / f"{name}.calls").read_text().splitlines()
    except FileNotFoundError:
        return []
