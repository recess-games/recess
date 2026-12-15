"""Where our files live (XDG directories), and JSON files written atomically."""

import fcntl
import json
import os
import tempfile
from collections.abc import Iterator
from contextlib import contextmanager
from pathlib import Path
from typing import Any

APP_DIR = "recess"


def _xdg_home(variable: str, fallback: str) -> Path:
    """The variable, unless it's empty or not absolute (the XDG spec says to ignore it then)."""
    value = os.environ.get(variable, "")
    return Path(value) if os.path.isabs(value) else Path.home() / fallback


def config_dir() -> Path:
    """$XDG_CONFIG_HOME/recess, falling back to ~/.config/recess."""
    return _xdg_home("XDG_CONFIG_HOME", ".config") / APP_DIR


def data_dir() -> Path:
    """$XDG_DATA_HOME/recess, falling back to ~/.local/share/recess."""
    return _xdg_home("XDG_DATA_HOME", ".local/share") / APP_DIR


def cache_dir() -> Path:
    """$XDG_CACHE_HOME/recess, falling back to ~/.cache/recess. Large temporary files go
    here rather than /tmp, which is often in RAM."""
    return _xdg_home("XDG_CACHE_HOME", ".cache") / APP_DIR


def runtime_dir() -> Path:
    """$XDG_RUNTIME_DIR/recess: per user, private, cleared at logout. Sockets and lock
    files go here. Falls back to the cache folder when there's no runtime dir.
    """
    value = os.environ.get("XDG_RUNTIME_DIR", "")
    return Path(value) / APP_DIR if os.path.isabs(value) else cache_dir()


def read_json_object(path: Path, what: str) -> dict[str, Any] | None:
    """Read a file holding one JSON object. None if the file doesn't exist.

    Raises ValueError, naming `what` and the path, if it exists but isn't a JSON object.
    Validating the fields is the caller's job.
    """
    try:
        text = path.read_text(encoding="utf-8")
    except FileNotFoundError:
        return None

    try:
        data = json.loads(text)
    except ValueError as e:
        raise ValueError(f"{what} file {path} is not valid JSON: {e}") from e
    if not isinstance(data, dict):
        raise ValueError(f"{what} file {path} is not a JSON object")  # noqa: TRY004
    return data


def write_json_atomic(
    path: Path, data: dict[str, Any], mode: int = 0o600, dir_mode: int = 0o700
) -> None:
    """Write `data` as JSON with file mode `mode`, through a temporary file and one rename, so a
    crash leaves the old content or the new, and the content is never in a looser file. A missing
    folder is created with `dir_mode`."""
    path.parent.mkdir(mode=dir_mode, parents=True, exist_ok=True)

    fd, tmp_name = tempfile.mkstemp(dir=path.parent, prefix=f".{path.stem}-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            os.fchmod(f.fileno(), mode)
            json.dump(data, f)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp_name, path)
    except BaseException:
        Path(tmp_name).unlink(missing_ok=True)
        raise

    # Make the rename durable too.
    dir_fd = os.open(path.parent, os.O_RDONLY | os.O_DIRECTORY)
    try:
        os.fsync(dir_fd)
    finally:
        os.close(dir_fd)


@contextmanager
def locked(path: Path, dir_mode: int = 0o700) -> Iterator[None]:
    """Hold an exclusive lock for a read-modify-write of `path`, across processes. The lock is
    on a sibling file, since the atomic rename replaces `path` itself."""
    path.parent.mkdir(mode=dir_mode, parents=True, exist_ok=True)
    lock_path = path.with_name(f".{path.name}.lock")
    fd = os.open(lock_path, os.O_RDWR | os.O_CREAT, 0o600)
    try:
        fcntl.flock(fd, fcntl.LOCK_EX)
        yield
    finally:
        os.close(fd)  # closing releases the lock


def last_line(path: Path) -> str | None:
    """The last non-blank line of a log, for an error message. None if it's missing or empty."""
    try:
        lines = path.read_text(errors="replace").strip().splitlines()
    except OSError:
        return None
    return lines[-1] if lines else None
