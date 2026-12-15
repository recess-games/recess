"""The splash before the store: the official size and shape, the logo then the loading loop,
and a plain black window without Google's videos. The videos here are stand-ins (any file will do: playback is the media
player's; what's checked is what the splash asks it to play)."""

from pathlib import Path

import pytest
from PySide6.QtCore import QCoreApplication, QEvent, Qt
from PySide6.QtMultimedia import QMediaPlayer

from recess.store.splash import LOADING, LOGO, Splash, splash_size


@pytest.mark.parametrize(
    "area, size",
    [
        ((3840, 2160), (1280, 600)),  # big screen: the videos' own size
        ((1920, 1080), (768, 360)),  # a third of the height binds
        ((1280, 1024), (728, 341)),  # narrow: width / 1.4 binds
    ],
)
def test_the_official_size(area, size):
    assert splash_size(*area) == size


def test_the_shape_is_the_videos():
    w, h = splash_size(1920, 1080)
    assert abs(h / w - 600 / 1280) < 0.01


@pytest.fixture
def splashes(qapp):
    made: list[Splash] = []
    yield made
    for s in made:
        s.finish()
        s.deleteLater()
    QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)


def media(tmp_path: Path, *names: str) -> Path:
    for name in names:
        (tmp_path / name).write_bytes(b"not really a video")
    return tmp_path


class Sources:
    """The player's sources and loop settings, as the splash sets them."""

    def __init__(self, monkeypatch):
        self.calls: list[tuple[str, int]] = []
        real = QMediaPlayer.setSource

        def set_source(player, url):
            self.calls.append((Path(url.toLocalFile()).name, player.loops()))
            real(player, url)

        monkeypatch.setattr(QMediaPlayer, "setSource", set_source)
        monkeypatch.setattr(QMediaPlayer, "play", lambda player: None)


def test_without_videos_its_a_plain_black_window(splashes):
    s = Splash(None)
    splashes.append(s)
    assert s.player is None
    image = s.grab().toImage()
    assert image.pixelColor(s.width() // 2, s.height() // 2).name() == "#000000"


def test_without_the_logo_its_a_plain_black_window(splashes, tmp_path):
    s = Splash(media(tmp_path, LOADING))
    splashes.append(s)
    assert s.player is None


def test_the_logo_plays_first_then_the_loading_loop(splashes, tmp_path, monkeypatch):
    sources = Sources(monkeypatch)
    s = Splash(media(tmp_path, LOGO, LOADING))
    splashes.append(s)
    assert sources.calls == [(LOGO, 1)]
    s._on_status(QMediaPlayer.MediaStatus.EndOfMedia)
    assert sources.calls[-1] == (LOADING, QMediaPlayer.Loops.Infinite)


def test_only_the_logos_end_switches(splashes, tmp_path, monkeypatch):
    sources = Sources(monkeypatch)
    s = Splash(media(tmp_path, LOGO, LOADING))
    splashes.append(s)
    s._on_status(QMediaPlayer.MediaStatus.BufferedMedia)
    s._on_status(QMediaPlayer.MediaStatus.EndOfMedia)
    s._on_status(QMediaPlayer.MediaStatus.EndOfMedia)  # the loop's ends: no switch
    assert [name for name, _ in sources.calls] == [LOGO, LOADING]


def test_the_logo_alone_stays(splashes, tmp_path, monkeypatch):
    sources = Sources(monkeypatch)
    s = Splash(media(tmp_path, LOGO))
    splashes.append(s)
    s._on_status(QMediaPlayer.MediaStatus.EndOfMedia)
    assert [name for name, _ in sources.calls] == [LOGO]


def test_finish_stops_and_closes(splashes, tmp_path, monkeypatch):
    Sources(monkeypatch)
    s = Splash(media(tmp_path, LOGO, LOADING))
    splashes.append(s)
    s.show()
    assert s.isVisible()
    s.finish()
    assert not s.isVisible()
    assert s.player is not None
    assert s.player.playbackState() == QMediaPlayer.PlaybackState.StoppedState


def test_its_borderless_and_floats_on_tiling_compositors(splashes):
    """Hyprland and Sway float a window whose minimum and maximum sizes are equal."""
    s = Splash(None)
    splashes.append(s)
    assert s.windowFlags() & Qt.WindowType.FramelessWindowHint
    assert s.windowFlags() & Qt.WindowType.SplashScreen == Qt.WindowType.SplashScreen
    assert s.minimumSize() == s.maximumSize() == s.size()


def test_its_corners_are_rounded(splashes):
    s = Splash(None)
    splashes.append(s)
    assert s.testAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
    image = s.grab().toImage()
    assert image.pixelColor(0, 0).alpha() == 0  # outside the corner's curve
    assert image.pixelColor(s.width() // 2, 0).alpha() == 255  # the top edge's middle
