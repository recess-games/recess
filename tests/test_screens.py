"""The monitor a game's resolution is chosen for."""

from PySide6.QtCore import QRect

from recess.core.display import Size
from recess.store import screens


class FakeScreen:
    def __init__(self, width, height, ratio=1.0):
        self._geometry = QRect(0, 0, width, height)
        self._ratio = ratio

    def geometry(self):
        return self._geometry

    def devicePixelRatio(self):
        return self._ratio


def test_physical_pixels_undo_the_compositors_scale():
    """A 3840x2160 output at scale 1.5 shows Qt 2560x1440 logical pixels."""
    assert screens.physical_size(FakeScreen(2560, 1440, 1.5)) == Size(3840, 2160)  # type: ignore[arg-type]
    assert screens.physical_size(FakeScreen(1920, 1080)) == Size(1920, 1080)  # type: ignore[arg-type]


def test_fractional_scales_round_to_the_mode():
    """3440x1440 at 1.25: Qt reports 2752x1152."""
    assert screens.physical_size(FakeScreen(2752, 1152, 1.25)) == Size(3440, 1440)  # type: ignore[arg-type]


def test_a_given_screen_is_used_as_is():
    assert screens.monitor_size(FakeScreen(1920, 1200)) == Size(1920, 1200)  # type: ignore[arg-type]


def test_an_empty_screen_isnt_a_monitor():
    assert screens.monitor_size(FakeScreen(0, 0)) is None  # type: ignore[arg-type]


def test_no_display_server_means_no_monitor(monkeypatch):
    """Qt would end the process: the lookup gives up first."""
    monkeypatch.delenv("WAYLAND_DISPLAY", raising=False)
    monkeypatch.delenv("DISPLAY", raising=False)
    started = []
    monkeypatch.setattr(screens, "QGuiApplication", _Refuse(started))
    assert screens.monitor_size() is None
    assert started == []


class _Refuse:
    """Stands in for QGuiApplication: no app yet, and starting one is recorded."""

    def __init__(self, started):
        self.started = started

    def instance(self):
        return None

    def __call__(self, *args):
        self.started.append(args)
