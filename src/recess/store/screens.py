"""The monitor a game's resolution is chosen for, from Qt (so on any compositor)."""

import logging
import os

from PySide6.QtGui import QGuiApplication, QScreen

from recess.core.display import Size

log = logging.getLogger(__name__)

_app: QGuiApplication | None = None  # the CLI's, kept alive while the process runs


def physical_size(screen: QScreen) -> Size:
    """The screen's mode in physical pixels: Qt reports logical ones, scaled by the
    compositor's output scale."""
    geometry = screen.geometry()
    ratio = screen.devicePixelRatio()
    return Size(round(geometry.width() * ratio), round(geometry.height() * ratio))


def monitor_size(screen: QScreen | None = None) -> Size | None:
    """`screen`'s size, or the primary screen's, starting a Qt application if there's none.
    None when there's no display."""
    global _app
    if screen is None:
        if QGuiApplication.instance() is None:
            # Qt ends the process, rather than raising, when it can't reach a display.
            if not (os.environ.get("WAYLAND_DISPLAY") or os.environ.get("DISPLAY")):
                log.warning("no display to ask for the monitor's size")
                return None
            _app = QGuiApplication([])
        screen = QGuiApplication.primaryScreen()
    if screen is None or screen.geometry().isEmpty():
        log.warning("no monitor found")
        return None
    return physical_size(screen)
