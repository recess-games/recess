"""Shared fixtures.

One QApplication for the whole run: Qt allows a single application object per process, and
QtWebEngine needs a GUI application, created after QtWebEngineWidgets is imported. Tests run
on the offscreen platform so they need no display.
"""

import os

import pytest

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")


@pytest.fixture(scope="session")
def qapp():
    import PySide6.QtWebEngineWidgets  # noqa: F401  (must be imported before the app exists)
    from PySide6.QtWidgets import QApplication

    app = QApplication.instance() or QApplication([])
    yield app


@pytest.fixture
def ports(monkeypatch):
    """Free ports for PCS (recv, send), patched in as the ones the host listens on."""
    from recess import constants
    from tests.support import free_port

    recv, send = free_port(), free_port()
    monkeypatch.setattr(constants, "PCS_RECV_PORT", recv)
    monkeypatch.setattr(constants, "PCS_SEND_PORT", send)
    return recv, send


@pytest.fixture
def tools(tmp_path, monkeypatch):
    """A folder for fake tools (tests.support.fake_tool), first on PATH."""
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir()
    monkeypatch.setenv("PATH", f"{bin_dir}{os.pathsep}{os.environ['PATH']}")
    return bin_dir


@pytest.fixture
def no_tools(tmp_path, monkeypatch):
    """PATH with nothing on it."""
    empty = tmp_path / "empty"
    empty.mkdir()
    monkeypatch.setenv("PATH", str(empty))
