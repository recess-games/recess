"""The files setup adds to Android, through Waydroid's overlay folder: a file there appears in
Android at the same path, over the image. Only what can't be in our image
(recess-games/android-image): Google's files, and the user's adb key if there is one. Two halves:

    as the user   check_waydroid() checks that Waydroid runs our image; stage() puts every file
                  together in a folder, at its overlay path.
    as root       install() copies exactly the files in FILES from that folder into the overlay
                  and records them; remove() deletes what the record lists.

The root half takes only paths listed in FILES and only regular files inside the staged folder.
"""

import configparser
import json
import logging
import os
import shutil
import stat
import subprocess
from pathlib import Path

from recess.android import google_files, waydroid
from recess.android.waydroid import WaydroidError

log = logging.getLogger(__name__)

# The oldest image this version works with: ro.recess.image, set by the image (recess.mk).
MIN_IMAGE = 2
IMAGE_CHANNEL = "https://recess-games.github.io/android-image"
IMAGE_COMMAND = (
    f"sudo waydroid init -f -s GAPPS -c {IMAGE_CHANNEL}/system -v {IMAGE_CHANNEL}/vendor"
)

WAYDROID_CFG = Path("/var/lib/waydroid/waydroid.cfg")
OVERLAY_DIR = "var/lib/waydroid/overlay"  # relative to the root the root half works in
RECORD = "var/lib/recess/overlay-files.json"

# Every file installed, by overlay path, and where it comes from:
#   google    downloaded from Google (google_files), by its file name
#   adb       the user's adb public key. Only for debugging, so left out when there's none
FILES: tuple[tuple[str, str], ...] = (
    (
        "system/priv-app/PlayClientServicePrebuilt/PlayClientServicePrebuilt.apk",
        "google",
    ),
    ("system/framework/app-inputmapping.jar", "google"),
    ("system/framework/app-playeventsservice.jar", "google"),
    ("adb_keys", "adb"),
)
OPTIONAL = frozenset({"adb_keys"})


class OverlayError(Exception):
    """The overlay can't be put together or installed. The message says why."""


# --- checking the image (as the user) -------------------------------------------------------


def read_image_file(image: Path, path: str) -> bytes:
    """One file from an EROFS image, without root or mounting. dump.erofs may exit 0 when the
    file is missing, so an empty result counts as missing."""
    cmd = ["dump.erofs", "--cat", f"--path={path}", str(image)]
    try:
        result = subprocess.run(cmd, capture_output=True, check=False)
    except FileNotFoundError:
        raise OverlayError("dump.erofs not found: install erofs-utils") from None
    if result.returncode != 0 or not result.stdout:
        raise OverlayError(f"{image}: couldn't read {path}")
    return result.stdout


def _props(text: str) -> dict[str, str]:
    props = {}
    for line in text.splitlines():
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            key, value = line.split("=", 1)
            props[key.strip()] = value.strip()
    return props


def _waydroid_config(cfg: Path) -> configparser.SectionProxy:
    parser = configparser.ConfigParser()
    try:
        with cfg.open() as f:
            parser.read_file(f)
        return parser["waydroid"]
    except (OSError, KeyError, configparser.Error):
        raise OverlayError(f"no Waydroid config in {cfg}: run `sudo waydroid init` first") from None


def check_waydroid(cfg: Path = WAYDROID_CFG) -> None:
    """Check that Waydroid runs our image and can take the overlay. Raises OverlayError saying
    what to fix."""
    if shutil.which("waydroid") is None:
        raise OverlayError("Waydroid isn't installed")
    config = _waydroid_config(cfg)
    if config.get("mount_overlays", "True").strip().lower() != "true":
        raise OverlayError(
            f"Waydroid's overlays are off (mount_overlays in {cfg}). Waydroid turns them off "
            "itself when mounting fails: set it to True and check `waydroid log`."
        )
    images = Path(config.get("images_path", "").strip() or "/var/lib/waydroid/images")
    system = images / "system.img"
    if not system.is_file():
        raise OverlayError(f"{system} not found: check images_path in {cfg}")
    try:
        running = waydroid.status().running
    except WaydroidError as e:
        raise OverlayError(str(e)) from e
    if running:
        raise OverlayError("the Waydroid session is running: stop it (`waydroid session stop`)")

    props = _props(read_image_file(system, "/system/build.prop").decode(errors="replace"))
    try:
        version = int(props.get("ro.recess.image", "0"))
    except ValueError:
        version = 0
    if version < MIN_IMAGE:
        what = (
            f"version {version} of Recess's Android image" if version else "another Android image"
        )
        raise OverlayError(
            f"{images} holds {what}; this Recess needs its own, version {MIN_IMAGE} or newer. "
            f"Get it with:\n  {IMAGE_COMMAND}"
        )


# --- putting the overlay together (as the user) ---------------------------------------------


def adb_public_key() -> bytes | None:
    """The user's adb public key, if they have one."""
    home = Path(os.environ.get("ANDROID_USER_HOME") or Path.home() / ".android")
    try:
        key = (home / "adbkey.pub").read_bytes()
    except OSError:
        return None
    return key if key.endswith(b"\n") else key + b"\n"


def stage(dest: Path, google_dir: Path | None = None) -> None:
    """Every file in FILES under `dest`, at its overlay path."""
    google_dir = google_dir or google_files.default_dir()
    if google_files.installed_version(google_dir) is None:
        raise OverlayError(f"Google's files aren't in {google_dir}: run `recess android download`")
    for path, source in FILES:
        name = path.rsplit("/", 1)[-1]
        if source == "google":
            data = (google_dir / name).read_bytes()
        else:
            key = adb_public_key()
            if key is None:
                continue
            data = key
        target = dest / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)


# --- installing (as root) -------------------------------------------------------------------


def _read_record(path: Path) -> list[str]:
    try:
        data = json.loads(path.read_text())
    except (OSError, ValueError):
        return []
    listed = data.get("files") if isinstance(data, dict) else None
    if not isinstance(listed, list):
        return []
    # Relative paths only: the record can't make remove() delete outside the overlay.
    return [p for p in listed if isinstance(p, str) and _safe_relative(p)]


def _safe_relative(path: str) -> bool:
    parts = path.split("/")
    return bool(path) and not path.startswith("/") and ".." not in parts and "" not in parts


def _read_staged(staged: Path, path: str) -> bytes:
    """A regular file inside `staged`, never through a symlink out of it."""
    base = os.path.realpath(staged)
    source = os.path.join(base, path)
    if os.path.realpath(source) != source:
        raise OverlayError(f"staged {path}: is or goes through a symlink")
    try:
        fd = os.open(source, os.O_RDONLY | os.O_NOFOLLOW)
    except OSError as e:
        raise OverlayError(f"staged {path}: {e.strerror}") from None
    if not stat.S_ISREG(os.fstat(fd).st_mode):
        os.close(fd)
        raise OverlayError(f"staged {path}: not a regular file")
    with os.fdopen(fd, "rb") as f:
        return f.read()


def _make_dirs(overlay: Path, path: str) -> None:
    folder = overlay
    for part in path.split("/")[:-1]:
        folder = folder / part
        if not folder.is_dir():
            folder.mkdir()
            folder.chmod(0o755)


def _write(dest: Path, data: bytes, mode: int) -> None:
    tmp = dest.with_name(f".{dest.name}.recess-tmp")
    tmp.unlink(missing_ok=True)
    fd = os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, mode)
    with os.fdopen(fd, "wb") as f:
        os.fchmod(f.fileno(), mode)
        f.write(data)
    os.replace(tmp, dest)


def _prune(overlay: Path, path: str) -> None:
    """Remove the now-empty folders above `path`, keeping the overlay's top-level folders."""
    parts = path.split("/")[:-1]
    while len(parts) > 1:
        try:
            (overlay / "/".join(parts)).rmdir()
        except OSError:  # not empty (or not there)
            return
        parts.pop()


def install(staged: Path, root: Path = Path("/")) -> None:
    """Copy the staged files into the overlay and record them. Nothing is written unless every
    file is there (but for the OPTIONAL ones) and no path is taken by a file that isn't
    ours."""
    overlay = root / OVERLAY_DIR
    record = root / RECORD
    previous = _read_record(record)
    taken = [p for p, _ in FILES if os.path.lexists(overlay / p) and p not in previous]
    if taken:
        raise OverlayError(
            f"these files in {overlay} aren't from Recess; move them away first:\n  "
            + "\n  ".join(taken)
        )
    contents = {
        p: _read_staged(staged, p)
        for p, _ in FILES
        if p not in OPTIONAL or os.path.lexists(staged / p)
    }

    overlay.mkdir(parents=True, exist_ok=True)
    installed = []
    for path, data in contents.items():
        _make_dirs(overlay, path)
        _write(overlay / path, data, 0o644)
        installed.append(path)
        log.info("installed %s", overlay / path)
    for path in previous:
        if path not in contents:  # from an older version
            (overlay / path).unlink(missing_ok=True)
            _prune(overlay, path)
    record.parent.mkdir(parents=True, exist_ok=True)
    _write(record, (json.dumps({"files": installed}, indent=1) + "\n").encode(), 0o644)


def remove(root: Path = Path("/")) -> None:
    """Delete the recorded files and the folders they leave empty. Nothing else is touched."""
    overlay = root / OVERLAY_DIR
    record = root / RECORD
    for path in _read_record(record):
        (overlay / path).unlink(missing_ok=True)
        _prune(overlay, path)
        log.info("removed %s", overlay / path)
    record.unlink(missing_ok=True)
    try:
        record.parent.rmdir()
    except OSError:
        pass
