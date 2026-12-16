"""Opening the store from the app menu: the .desktop file, and errors without a terminal."""

import configparser
import shlex
import shutil
import subprocess
from pathlib import Path

import pytest
from PySide6.QtCore import QLockFile
from PySide6.QtWidgets import QMessageBox, QWidget

import recess.__main__ as cli
from recess.core import credentials

ENTRY = Path(__file__).parent.parent / "data" / f"{cli.DESKTOP_ID}.desktop"


@pytest.fixture(autouse=True)
def homes(tmp_path, monkeypatch):
    for name in ("DATA_HOME", "CONFIG_HOME", "CACHE_HOME", "RUNTIME_DIR"):
        monkeypatch.setenv(f"XDG_{name}", str(tmp_path / name.lower()))


@pytest.fixture
def dialogs(monkeypatch, qapp):
    shown = []
    monkeypatch.setattr(cli.QMessageBox, "critical", lambda parent, title, text: shown.append(text))
    return shown


def test_the_entry_opens_the_store():
    parser = configparser.ConfigParser(interpolation=None)
    parser.read(ENTRY)
    command, *argv = shlex.split(parser["Desktop Entry"]["Exec"])
    args = cli.build_parser().parse_args(argv)
    assert command == "recess"
    assert args.func is cli.cmd_store
    assert args.launcher


@pytest.mark.skipif(shutil.which("desktop-file-validate") is None, reason="needs the validator")
def test_the_entry_is_valid():
    result = subprocess.run(
        ["desktop-file-validate", str(ENTRY)], capture_output=True, text=True, check=False
    )
    assert (result.returncode, result.stdout) == (0, "")


def test_errors_from_the_menu_are_shown_in_a_window(dialogs):
    assert cli.main(["store", "--launcher"]) == 1
    assert dialogs == ["Not signed in. Run `recess login` first."]


def test_errors_from_a_terminal_are_only_printed(dialogs, capsys):
    assert cli.main(["store"]) == 1
    assert dialogs == []
    assert "Not signed in" in capsys.readouterr().err


def test_a_second_store_does_not_open(dialogs, tmp_path, monkeypatch):
    credentials.save(credentials.Credentials(email="a@example.com", refresh_token="t"))
    monkeypatch.setattr(cli, "StoreSession", lambda **k: pytest.fail("opened a second store"))
    path = tmp_path / "runtime_dir" / "recess" / "store.lock"
    path.parent.mkdir(parents=True)
    first = QLockFile(str(path))
    assert first.tryLock(0)
    assert cli.main(["store", "--launcher"]) == 1
    assert dialogs == ["The store is already open."]


def test_a_warning_shows_over_the_window_without_blocking_it(qapp):
    window = QWidget()
    cli._warn(window, "run setup")
    (box,) = window.findChildren(QMessageBox)
    assert box.isVisible() and not box.isModal()
    assert box.text() == "run setup"
    box.close()
