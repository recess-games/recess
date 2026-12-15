"""The splash shown while the store gets ready: a borderless black window with rounded corners
playing Google's logo animation, then its loading loop (a plain black window without the videos).
It goes as soon as the store page is ready.
"""

from pathlib import Path

from PySide6.QtCore import QRectF, Qt, QUrl
from PySide6.QtGui import QColor, QGuiApplication, QPainter, QPaintEvent
from PySide6.QtMultimedia import QMediaPlayer
from PySide6.QtMultimediaWidgets import QVideoWidget
from PySide6.QtWidgets import QVBoxLayout, QWidget

LOGO = "SplashScreenLogo.mp4"
LOADING = "LoadingIndicator.mp4"
VIDEO_WIDTH, VIDEO_HEIGHT = 1280, 600  # the videos', and so the window's, shape (15:32)
CORNER_RADIUS = 12


def splash_size(available_width: int, available_height: int) -> tuple[int, int]:
    """As high as a third of the work area (at most 600) and as wide as the work area / 1.4 (at
    most 1280), whichever binds first at the videos' shape."""
    height = min(available_height / 3, VIDEO_HEIGHT)
    width = min(available_width / 1.4, VIDEO_WIDTH)
    ratio = VIDEO_HEIGHT / VIDEO_WIDTH
    if height / width > ratio:  # the width binds
        return round(width), round(width * ratio)
    return round(height / ratio), round(height)


class Splash(QWidget):
    def __init__(self, media_dir: Path | None):
        super().__init__(
            None,
            Qt.WindowType.SplashScreen
            | Qt.WindowType.FramelessWindowHint
            | Qt.WindowType.WindowStaysOnTopHint,
        )
        self.setWindowTitle("Google Play Games")
        # Rounded corners: a translucent window with a rounded black panel painted on it.
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)

        screen = QGuiApplication.primaryScreen()
        area = screen.availableGeometry()
        width, height = splash_size(area.width(), area.height())
        # A fixed size makes tiling compositors float the window rather than tile it.
        self.setFixedSize(width, height)
        self.move(area.x() + (area.width() - width) // 2, area.y() + (area.height() - height) // 2)

        self.player: QMediaPlayer | None = None
        self._loading: Path | None = None
        if media_dir is not None and (media_dir / LOGO).is_file():
            self._play(media_dir)

    def _play(self, media_dir: Path) -> None:
        video = QVideoWidget(self)
        video.setAspectRatioMode(Qt.AspectRatioMode.KeepAspectRatio)
        layout = QVBoxLayout(self)
        # The video's square corners stay inside the rounded panel; its edges are black.
        layout.setContentsMargins(CORNER_RADIUS, 0, CORNER_RADIUS, 0)
        layout.addWidget(video)
        self.player = QMediaPlayer(self)
        self.player.setVideoOutput(video)
        loading = media_dir / LOADING
        self._loading = loading if loading.is_file() else None
        self.player.mediaStatusChanged.connect(self._on_status)
        self.player.setSource(QUrl.fromLocalFile(str(media_dir / LOGO)))
        self.player.play()

    def paintEvent(self, event: QPaintEvent) -> None:
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(QColor("black"))
        painter.drawRoundedRect(QRectF(self.rect()), CORNER_RADIUS, CORNER_RADIUS)

    def _on_status(self, status: QMediaPlayer.MediaStatus) -> None:
        """After the logo, the loading loop (if there is one; else the logo's last frame)."""
        if status != QMediaPlayer.MediaStatus.EndOfMedia or self._loading is None:
            return
        assert self.player is not None
        loading, self._loading = self._loading, None
        self.player.setLoops(QMediaPlayer.Loops.Infinite)
        self.player.setSource(QUrl.fromLocalFile(str(loading)))
        self.player.play()

    def finish(self) -> None:
        """The store is showing: stop playing and go."""
        if self.player is not None:
            self.player.stop()
        self.close()
