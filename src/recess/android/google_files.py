"""Google's files, downloaded from Google: PCS and two framework jars for Android, and
the start-up splash's two videos for the store.

They come from the official client's "Full" package on Google Update:

    ask      the update server → version, HTTPS URLs, size, SHA-256
    fetch    the .crx3 (~914 MB), hashed as it arrives
    unzip    its one zip entry: the installer, a 7-Zip self-extractor (~914 MB)
    un-7z    only emulator/avd/aggregate.img (~2.5 GB) and the splash videos
    locate   GPT → super → LP metadata → byte offsets of system_a and product_a
    dump     the three Android files with debugfs, straight from the image at those offsets
    keep     the files and version.json; everything else is deleted

Runs as the user. The kept files are Google's: they stay on this machine, never redistributed.
"""

import hashlib
import io
import json
import logging
import mmap
import os
import shutil
import struct
import subprocess
import tempfile
import zipfile
import zlib
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path

import py7zr

from recess import constants
from recess.core import files, http

log = logging.getLogger(__name__)

IMAGE_PATH = "emulator/avd/aggregate.img"
# (partition, path inside it, name kept): PCS and the libraries it needs.
WANTED = (
    (
        "product_a",
        "/priv-app/PlayClientServicePrebuilt/PlayClientServicePrebuilt.apk",
        "PlayClientServicePrebuilt.apk",
    ),
    ("system_a", "/system/framework/app-inputmapping.jar", "app-inputmapping.jar"),
    ("system_a", "/system/framework/app-playeventsservice.jar", "app-playeventsservice.jar"),
)
# (path in the installer's archives, name kept): the store's splash (store/splash.py).
CLIENT_FILES = (
    ("service/content/SplashScreenLogo.mp4", "SplashScreenLogo.mp4"),
    ("service/content/LoadingIndicator.mp4", "LoadingIndicator.mp4"),
)
KEPT = tuple(name for _, _, name in WANTED) + tuple(name for _, name in CLIENT_FILES)
VERSION_FILE = "version.json"
# For the free-space check: it's ~2.5 GB now.
IMAGE_SIZE_ESTIMATE = 3 << 30

Progress = Callable[[int, int], None]  # (bytes done, bytes total)


class GoogleFilesError(Exception):
    """Getting Google's files failed. The message says which step and why."""


@dataclass(frozen=True)
class Package:
    """The package an update check offers."""

    version: str
    urls: tuple[str, ...]  # HTTPS mirrors, in the server's order
    size: int
    sha256: str  # lowercase hex


# --- 1. ask ---------------------------------------------------------------------------------


def update_request(current: str | None) -> bytes:
    """The update check for the client's Full package. With `current`, the server answers
    noupdate when that's still the newest version."""
    body = {
        "request": {
            "protocol": constants.UPDATE_PROTOCOL,
            "updater": "Omaha",
            "updaterversion": constants.UPDATE_UPDATER_VERSION,
            "ismachine": 1,
            "acceptformat": "crx3,download,puff,run",
            "os": {"platform": "win", "version": constants.UPDATE_OS_VERSION, "arch": "x64"},
            "arch": "x64",
            "app": [
                {
                    "appid": constants.CLIENT_UPDATE_APP_ID,
                    "version": current or "0.0.0.0",
                    "brand": constants.CLIENT_UPDATE_BRAND,
                    "ap": constants.CLIENT_UPDATE_AP_FULL,
                    "lang": "en",
                    "updatecheck": {},
                }
            ],
        }
    }
    return json.dumps(body).encode()


def parse_update(data: dict) -> Package | None:
    """The offered package, or None for noupdate. Raises GoogleFilesError on anything else."""
    try:
        app = data["response"]["app"][0]
        check = app["updatecheck"]
        status = check["status"]
        if status == "noupdate":
            return None
        if status != "ok":
            raise GoogleFilesError(f"update check: status {status!r}")
        manifest = check["manifest"]
        (package,) = manifest["packages"]["package"]
        urls = tuple(
            u["codebase"] + package["name"]
            for u in check["urls"]["url"]
            if u["codebase"].startswith("https://")
        )
        result = Package(
            version=manifest["version"],
            urls=urls,
            size=int(package["size"]),
            sha256=package["hash_sha256"].lower(),
        )
    except (KeyError, IndexError, TypeError, ValueError) as e:
        raise GoogleFilesError(f"update check: unexpected response ({e!r})") from None
    if not result.urls:
        raise GoogleFilesError("update check: no HTTPS download URL offered")
    return result


def check(current: str | None = None) -> Package | None:
    """Ask Google's update server for the Full package. None: `current` is the newest."""
    data = http.post(
        constants.UPDATE_URL, update_request(current), "application/json", prefix=b")]}'"
    )
    return parse_update(data)


# --- 2. fetch -------------------------------------------------------------------------------


def _download_from(url: str, dest: Path, total: int, progress: Progress | None) -> tuple[int, str]:
    """One mirror: download to `dest`, hashing as it arrives. Returns (bytes, SHA-256 hex)."""
    digest = hashlib.sha256()
    done = 0

    def on_chunk(chunk: bytes) -> None:
        nonlocal done
        digest.update(chunk)
        done += len(chunk)
        if progress is not None:
            progress(done, total)

    log.info("downloading %s", url)
    with dest.open("wb") as out:
        size = http.download(url, out, on_chunk)
    return size, digest.hexdigest()


def download(package: Package, dest: Path, progress: Progress | None = None) -> None:
    """Download the package to `dest`, trying each mirror in turn. The size and SHA-256 must
    match the update response; otherwise nothing is left behind."""
    errors = []
    for url in package.urls:
        try:
            size, sha256 = _download_from(url, dest, package.size, progress)
        except (OSError, http.RequestError, http.MalformedUrlError) as e:
            dest.unlink(missing_ok=True)
            errors.append(f"{url}: {e}")
            continue
        if size != package.size or sha256 != package.sha256:
            dest.unlink(missing_ok=True)
            errors.append(f"{url}: got {size} bytes, SHA-256 {sha256}")
            continue
        return
    raise GoogleFilesError("download failed:\n  " + "\n  ".join(errors))


# --- 3. unzip -------------------------------------------------------------------------------


def unpack_installer(crx: Path, dest_dir: Path) -> Path:
    """The installer from the CRX: a header and a zip whose only .exe is the installer.
    zipfile finds the zip from its end, so the header in front doesn't matter."""
    try:
        with zipfile.ZipFile(crx) as z:
            exes = [n for n in z.namelist() if n.lower().endswith(".exe") and "/" not in n]
            if len(exes) != 1:
                raise GoogleFilesError(f"package: expected one installer, found {exes}")
            dest = dest_dir / exes[0]
            with z.open(exes[0]) as src, dest.open("wb") as out:
                shutil.copyfileobj(src, out, 1 << 20)
    except zipfile.BadZipFile as e:
        raise GoogleFilesError(f"package: not a zip ({e})") from None
    return dest


# --- 4. un-7z -------------------------------------------------------------------------------

SEVENZIP_SIGNATURE = b"7z\xbc\xaf\x27\x1c"


def find_7z_archives(path: Path) -> list[int]:
    """Offsets of the 7z archives inside a self-extractor. The signature also occurs in the
    extractor's own code, so an offset counts only if its start header's CRC is valid and the
    header it points to lies inside the file."""
    offsets = []
    with path.open("rb") as f, mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ) as m:
        size = len(m)
        i = m.find(SEVENZIP_SIGNATURE)
        while i != -1:
            if i + 32 <= size:
                (crc,) = struct.unpack_from("<I", m, i + 8)
                next_offset, next_size = struct.unpack_from("<QQ", m, i + 12)
                header_ok = zlib.crc32(m[i + 12 : i + 32]) == crc
                if header_ok and i + 32 + next_offset + next_size <= size:
                    offsets.append(i)
            i = m.find(SEVENZIP_SIGNATURE, i + 1)
    return offsets


class _OffsetFile(io.RawIOBase):
    """A read-only view of a file from `offset` on: py7zr expects the archive at position 0."""

    def __init__(self, path: Path, offset: int):
        self._f = path.open("rb")
        self._offset = offset
        self._f.seek(offset)

    def readable(self) -> bool:
        return True

    def seekable(self) -> bool:
        return True

    def seek(self, pos: int, whence: int = io.SEEK_SET) -> int:
        if whence == io.SEEK_SET:
            pos += self._offset
        return self._f.seek(pos, whence) - self._offset

    def tell(self) -> int:
        return self._f.tell() - self._offset

    def readinto(self, buffer) -> int:  # pyright: ignore[reportIncompatibleMethodOverride]
        data = self._f.read(len(buffer))
        buffer[: len(data)] = data
        return len(data)

    def close(self) -> None:
        self._f.close()
        super().close()


def extract(installer: Path, dest_dir: Path, paths: list[str]) -> dict[str, Path]:
    """Only `paths` from the installer's archives, whichever archive holds each."""
    left = set(paths)
    for offset in find_7z_archives(installer):
        if not left:
            break
        with py7zr.SevenZipFile(io.BufferedReader(_OffsetFile(installer, offset))) as z:
            here = sorted(left & set(z.getnames()))
            if not here:
                continue
            log.info("extracting %s from the archive at %d", ", ".join(here), offset)
            z.extract(path=dest_dir, targets=here)
        left -= set(here)
    if left:
        raise GoogleFilesError(f"installer: no archive holds {', '.join(sorted(left))}")
    got = {path: dest_dir / path for path in paths}
    for path, file in got.items():
        if not file.is_file():
            raise GoogleFilesError(f"installer: {path} wasn't extracted")
    return got


# --- 5. locate ------------------------------------------------------------------------------

SECTOR = 512
LP_METADATA_MAGIC = 0x414C5030
LP_METADATA_OFFSET = 4096 + 2 * 4096  # reserved area, then primary and backup geometry


def partition_offsets(image: Path, names: set[str]) -> dict[str, int]:
    """Byte offsets in `image` of the dynamic partitions `names`: GPT → `super` → its LP
    metadata. Other partitions (empty B slots among them) are ignored. A wanted partition must
    be one contiguous extent: debugfs reads it at a single offset."""
    with image.open("rb") as f:
        f.seek(SECTOR)
        header = f.read(92)
        if header[:8] != b"EFI PART":
            raise GoogleFilesError("image: no GPT header")
        entries_lba, count, entry_size = struct.unpack_from("<QII", header, 72)
        f.seek(entries_lba * SECTOR)
        table = f.read(count * entry_size)
        super_start = None
        for i in range(count):
            entry = table[i * entry_size : (i + 1) * entry_size]
            name = entry[56:128].decode("utf-16-le").rstrip("\0")
            if name == "super":
                super_start = struct.unpack_from("<Q", entry, 32)[0] * SECTOR
        if super_start is None:
            raise GoogleFilesError("image: no super partition")

        f.seek(super_start + LP_METADATA_OFFSET)
        meta = f.read(1 << 16)
    (magic,) = struct.unpack_from("<I", meta, 0)
    if magic != LP_METADATA_MAGIC:
        raise GoogleFilesError("image: no LP metadata in super")
    (header_size,) = struct.unpack_from("<I", meta, 8)
    parts_off, parts_n, parts_size, ext_off, ext_n, ext_size = struct.unpack_from("<6I", meta, 80)
    tables = meta[header_size:]
    found = {}
    for i in range(parts_n):
        p = tables[parts_off + i * parts_size :]
        name = p[:36].rstrip(b"\0").decode()
        if name not in names:
            continue
        first, n_extents = struct.unpack_from("<II", p, 40)
        if n_extents != 1:
            raise GoogleFilesError(f"image: {name} has {n_extents} extents, expected 1")
        if first >= ext_n:
            raise GoogleFilesError(f"image: {name}'s extent {first} isn't in the table")
        _, target_type, target_sector, _ = struct.unpack_from(
            "<QIQI", tables, ext_off + first * ext_size
        )
        if target_type != 0:  # LP_TARGET_TYPE_LINEAR
            raise GoogleFilesError(f"image: {name} isn't a linear extent")
        found[name] = super_start + target_sector * SECTOR
    missing = names - found.keys()
    if missing:
        raise GoogleFilesError(f"image: partitions not found: {sorted(missing)}")
    return found


# --- 6. dump --------------------------------------------------------------------------------


def debugfs() -> str:
    """Its path. Some distributions keep it in sbin, outside a user's PATH."""
    path = os.pathsep.join((os.environ.get("PATH", ""), "/usr/sbin", "/sbin"))
    found = shutil.which("debugfs", path=path)
    if found is None:
        raise GoogleFilesError("debugfs not found: install e2fsprogs")
    return found


def dump(image: Path, offset: int, path: str, dest: Path) -> None:
    """One file from the ext4 filesystem at `offset` in `image`, with debugfs (no root, no copy
    of the partition). debugfs exits 0 even when the file is missing, so check the result."""
    dest.unlink(missing_ok=True)
    result = subprocess.run(
        [debugfs(), "-R", f"dump {path} {dest}", f"{image}?offset={offset}"],
        capture_output=True,
        text=True,
        check=False,
    )
    if result.returncode != 0 or not dest.is_file() or dest.stat().st_size == 0:
        message = (result.stderr or result.stdout).strip().splitlines()[-1:]
        raise GoogleFilesError(f"image: couldn't read {path}: {' '.join(message)}")


# --- 7. keep, and the whole run -------------------------------------------------------------


def default_dir() -> Path:
    """Where the files are kept: $XDG_DATA_HOME/recess/android/google."""
    return files.data_dir() / "android" / "google"


def installed_version(dest_dir: Path) -> str | None:
    """The version in `dest_dir`, if version.json is there, lists every file kept (a record
    from before a file was added doesn't), and each is intact."""
    try:
        record = json.loads((dest_dir / VERSION_FILE).read_text())
        if not set(KEPT) <= set(record["files"]):
            return None
        for name, sha256 in record["files"].items():
            if hashlib.sha256((dest_dir / name).read_bytes()).hexdigest() != sha256:
                return None
        return record["version"]
    except (OSError, ValueError, KeyError, TypeError, AttributeError):
        return None


def _check_space(folder: Path, package: Package) -> None:
    # At most two big files at once: package + installer, then installer + image.
    needed = package.size + max(package.size, IMAGE_SIZE_ESTIMATE)
    free = shutil.disk_usage(folder).free
    if free < needed:
        raise GoogleFilesError(
            f"not enough free space in {folder}: {free >> 20} MiB, need {needed >> 20} MiB"
        )


def fetch(
    dest_dir: Path | None = None,
    work_parent: Path | None = None,
    progress: Progress | None = None,
) -> tuple[str, bool]:
    """Make sure `dest_dir` holds the newest files. Returns (version, whether it changed).

    The work happens in a temporary folder under `work_parent` (the cache folder), which is
    always deleted. The kept files are replaced only once every new one is out.
    """
    dest_dir = dest_dir or default_dir()
    work_parent = work_parent or files.cache_dir()
    current = installed_version(dest_dir)
    package = check(current)
    if package is None:
        if current is None:
            raise GoogleFilesError("update check: no package offered")
        return current, False

    work_parent.mkdir(parents=True, exist_ok=True)
    _check_space(work_parent, package)
    debugfs()  # missing? say so before the long download
    with tempfile.TemporaryDirectory(prefix="download-", dir=work_parent) as tmp:
        work = Path(tmp)
        crx = work / "package.crx3"
        download(package, crx, progress)
        installer = unpack_installer(crx, work)
        crx.unlink()
        got = extract(installer, work, [IMAGE_PATH, *(path for path, _ in CLIENT_FILES)])
        installer.unlink()
        image = got[IMAGE_PATH]
        offsets = partition_offsets(image, {part for part, _, _ in WANTED})
        out = work / "out"
        out.mkdir()
        for part, path, name in WANTED:
            dump(image, offsets[part], path, out / name)
        for path, name in CLIENT_FILES:
            shutil.move(got[path], out / name)

        record = {
            "version": package.version,
            "files": {name: hashlib.sha256((out / name).read_bytes()).hexdigest() for name in KEPT},
        }
        dest_dir.mkdir(parents=True, exist_ok=True)
        # Deleted first and written last: an interrupted run never claims a mix of versions.
        (dest_dir / VERSION_FILE).unlink(missing_ok=True)
        for name in KEPT:
            shutil.move(out / name, dest_dir / name)
        (dest_dir / VERSION_FILE).write_text(json.dumps(record, indent=1) + "\n")
    return package.version, True
