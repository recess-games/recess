"""Shared file helpers: XDG dirs, JSON objects, atomic writes, cross-process locking.

The credential tests cover write_json_atomic's 0600/0700 behaviour in depth; these cover the rest.
"""

import fcntl
import os
import stat
from pathlib import Path

import pytest

from recess.core import files


def mode(path: Path) -> int:
    return stat.S_IMODE(path.stat().st_mode)


# --- XDG dirs ----------------------------------------------------------------


def test_config_dir_uses_xdg(monkeypatch, tmp_path):
    monkeypatch.setenv("XDG_CONFIG_HOME", str(tmp_path))
    assert files.config_dir() == tmp_path / "recess"


def test_data_dir_uses_xdg(monkeypatch, tmp_path):
    monkeypatch.setenv("XDG_DATA_HOME", str(tmp_path))
    assert files.data_dir() == tmp_path / "recess"


@pytest.mark.parametrize("value", [None, "", "relative/path"])
def test_dirs_fall_back_to_home(monkeypatch, tmp_path, value):
    # XDG spec: ignore the variable when unset, empty or relative.
    monkeypatch.setenv("HOME", str(tmp_path))
    for var in ("XDG_CONFIG_HOME", "XDG_DATA_HOME"):
        if value is None:
            monkeypatch.delenv(var, raising=False)
        else:
            monkeypatch.setenv(var, value)
    assert files.config_dir() == tmp_path / ".config" / "recess"
    assert files.data_dir() == tmp_path / ".local" / "share" / "recess"


# --- read_json_object --------------------------------------------------------


def test_read_missing_is_none(tmp_path):
    assert files.read_json_object(tmp_path / "x.json", "thing") is None


def test_read_object(tmp_path):
    path = tmp_path / "x.json"
    path.write_text('{"a": 1}')
    assert files.read_json_object(path, "thing") == {"a": 1}


@pytest.mark.parametrize(
    ("content", "message"),
    [("nope", "not valid JSON"), ("[1]", "not a JSON object"), ("", "not valid JSON")],
)
def test_read_corrupt_names_what_and_path(tmp_path, content, message):
    path = tmp_path / "x.json"
    path.write_text(content)
    with pytest.raises(ValueError, match=message) as exc:
        files.read_json_object(path, "thing")
    assert str(exc.value).startswith(f"thing file {path}")


# --- write_json_atomic -------------------------------------------------------


def test_write_round_trip(tmp_path):
    path = tmp_path / "sub" / "x.json"
    files.write_json_atomic(path, {"k": "v"})
    assert files.read_json_object(path, "thing") == {"k": "v"}


def test_write_custom_modes(tmp_path):
    path = tmp_path / "new" / "x.json"
    files.write_json_atomic(path, {}, mode=0o644, dir_mode=0o755)
    assert mode(path) == 0o644
    assert mode(path.parent) == 0o755


def test_write_keeps_existing_dir_mode(tmp_path):
    folder = tmp_path / "existing"
    folder.mkdir(mode=0o755)
    folder.chmod(0o755)
    files.write_json_atomic(folder / "x.json", {})
    assert mode(folder) == 0o755


def test_write_temp_name_uses_stem(tmp_path, monkeypatch):
    seen = []
    real_replace = os.replace

    def spy(src, dst):
        seen.append(Path(src).name)
        real_replace(src, dst)

    monkeypatch.setattr("recess.core.files.os.replace", spy)
    files.write_json_atomic(tmp_path / "state.json", {})
    assert seen[0].startswith(".state-") and seen[0].endswith(".tmp")


# --- locked ------------------------------------------------------------------


def test_locked_is_exclusive(tmp_path):
    path = tmp_path / "state.json"
    lock_path = tmp_path / ".state.json.lock"
    with files.locked(path):
        # Another open file description (as another process would have) can't take it.
        fd = os.open(lock_path, os.O_RDWR)
        try:
            with pytest.raises(BlockingIOError):
                fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        finally:
            os.close(fd)

    # Released on exit.
    fd = os.open(lock_path, os.O_RDWR)
    try:
        fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
    finally:
        os.close(fd)


def test_locked_creates_folder_and_releases_on_error(tmp_path):
    path = tmp_path / "new" / "state.json"
    with pytest.raises(RuntimeError), files.locked(path):
        raise RuntimeError("inside")
    assert path.parent.is_dir()
    with files.locked(path):  # would block forever if the lock leaked
        pass


def test_lock_survives_replacing_the_file(tmp_path):
    # The lock is on a sibling, so the atomic rename of the guarded file doesn't drop it.
    path = tmp_path / "state.json"
    with files.locked(path):
        files.write_json_atomic(path, {"a": 1})
        fd = os.open(tmp_path / ".state.json.lock", os.O_RDWR)
        try:
            with pytest.raises(BlockingIOError):
                fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        finally:
            os.close(fd)
