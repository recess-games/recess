"""Google's Android files: the whole chain on a small fake of the real thing, never touching
Google. A disk image (GPT, LP metadata with an empty B slot, two ext4 filesystems made by
mke2fs -d) goes into a 7z archive inside a fake self-extractor, inside a CRX served locally."""

import hashlib
import io
import json
import shutil
import struct
import subprocess
import threading
import zipfile
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import py7zr
import pytest

from recess import constants
from recess.android import google_files as gf

pytestmark = pytest.mark.skipif(
    shutil.which("mke2fs") is None or shutil.which("debugfs") is None,
    reason="needs e2fsprogs (mke2fs, debugfs)",
)

PCS_BYTES = b"PK fake PCS apk " * 1000
INPUTMAPPING_BYTES = b"fake app-inputmapping.jar " * 300
EVENTS_BYTES = b"fake app-playeventsservice.jar " * 100
LOGO_BYTES = b"\0\0\0\x20ftypisom logo animation" * 20
LOADING_BYTES = b"\0\0\0\x20ftypisom loading loop" * 20
EXPECTED = {
    "PlayClientServicePrebuilt.apk": PCS_BYTES,
    "app-inputmapping.jar": INPUTMAPPING_BYTES,
    "app-playeventsservice.jar": EVENTS_BYTES,
    "SplashScreenLogo.mp4": LOGO_BYTES,
    "LoadingIndicator.mp4": LOADING_BYTES,
}
VERSION = "26.11.1167.1"
SECTOR = 512


# --- building the fake ----------------------------------------------------------------------


def ext4(tmp: Path, name: str, tree: dict[str, bytes]) -> bytes:
    root = tmp / f"{name}-root"
    for rel, data in tree.items():
        path = root / rel.lstrip("/")
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
    img = tmp / f"{name}.ext4"
    subprocess.run(
        ["mke2fs", "-q", "-F", "-t", "ext4", "-d", str(root), str(img), "4M"], check=True
    )
    return img.read_bytes()


def lp_metadata(partitions: list[tuple[str, int | None, int]]) -> bytes:
    """LP metadata header + tables. partitions: (name, start sector in super or None, sectors)."""
    part_entries, extents = b"", b""
    n_ext = 0
    for name, start, sectors in partitions:
        n = 0 if start is None else 1
        part_entries += struct.pack("<36sIIII", name.encode(), 0, n_ext, n, 0)
        if start is not None:
            extents += struct.pack("<QIQI", sectors, 0, start, 0)
            n_ext += 1
    header_size = 128
    parts_off, ext_off = 0, len(part_entries)
    header = struct.pack("<IHHI", gf.LP_METADATA_MAGIC, 10, 0, header_size)
    header += b"\0" * 32 + struct.pack("<I", len(part_entries) + len(extents)) + b"\0" * 32
    header += struct.pack("<6I", parts_off, len(partitions), 52, ext_off, n_ext, 24)
    header = header.ljust(header_size, b"\0")
    return header + part_entries + extents


def disk_image(tmp: Path) -> tuple[bytes, dict[str, int]]:
    """GPT (other partitions first, super second) → super with LP metadata → ext4 filesystems.
    Returns the image and the true byte offsets of system_a and product_a."""
    system = ext4(
        tmp,
        "system",
        {
            "/system/framework/app-inputmapping.jar": INPUTMAPPING_BYTES,
            "/system/framework/app-playeventsservice.jar": EVENTS_BYTES,
            "/system/build.prop": b"ro.fake=1\n",
        },
    )
    product = ext4(
        tmp,
        "product",
        {"/priv-app/PlayClientServicePrebuilt/PlayClientServicePrebuilt.apk": PCS_BYTES},
    )
    super_start = 64 * SECTOR
    system_sector = 2048  # 1 MiB into super
    product_sector = system_sector + len(system) // SECTOR
    meta = lp_metadata(
        [
            ("system_a", system_sector, len(system) // SECTOR),
            ("system_b", None, 0),  # empty B slot, as in the real image
            ("product_a", product_sector, len(product) // SECTOR),
        ]
    )
    super_bytes = bytearray(product_sector * SECTOR + len(product))
    super_bytes[gf.LP_METADATA_OFFSET : gf.LP_METADATA_OFFSET + len(meta)] = meta
    super_bytes[system_sector * SECTOR : system_sector * SECTOR + len(system)] = system
    super_bytes[product_sector * SECTOR :] = product

    entries = b""
    for name, first, size in [
        ("boot_a", 40, 8),
        ("super", super_start // SECTOR, len(super_bytes) // SECTOR),
    ]:
        entries += (
            b"\x01" * 16
            + b"\x02" * 16
            + struct.pack("<QQQ", first, first + size - 1, 0)
            + name.encode("utf-16-le").ljust(72, b"\0")
        )
    gpt = b"EFI PART" + b"\0" * 64 + struct.pack("<QII", 2, 2, 128)
    image = bytearray(super_start + len(super_bytes))
    image[SECTOR : SECTOR + len(gpt)] = gpt
    image[2 * SECTOR : 2 * SECTOR + len(entries)] = entries
    image[super_start:] = super_bytes
    offsets = {
        "system_a": super_start + system_sector * SECTOR,
        "product_a": super_start + product_sector * SECTOR,
    }
    return bytes(image), offsets


def seven_zip(members: dict[str, bytes]) -> bytes:
    buf = io.BytesIO()
    with py7zr.SevenZipFile(buf, "w") as z:
        for name, data in members.items():
            z.writestr(data, name)
    return buf.getvalue()


def installer(image: bytes) -> bytes:
    """A fake self-extractor: code with a stray 7z signature (bad CRC), a small archive without
    the image, then the main archive with it, then trailing data."""
    stub = b"MZ fake extractor " + gf.SEVENZIP_SIGNATURE + b"\0" * 40 + b" more code " * 50
    small = seven_zip({"Uninstaller.exe": b"MZ uninstaller" * 10})
    main = seven_zip(
        {
            "emulator/avd/bios.rom": b"bios" * 100,
            gf.IMAGE_PATH: image,
            "service/Service.exe": b"MZ service" * 100,
            "service/content/SplashScreenLogo.mp4": LOGO_BYTES,
            "service/content/LoadingIndicator.mp4": LOADING_BYTES,
        }
    )
    return stub + small + main + b"trailer"


def crx(installer_bytes: bytes, name: str = f"HPE-{VERSION}-CIP.exe") -> bytes:
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr(name, installer_bytes)
        z.writestr("manifest.json", "{}")
        z.writestr("_metadata/verified_contents.json", "[]")
    header = b"\x12\x34fake crx3 proof" * 4
    return b"Cr24" + struct.pack("<II", 3, len(header)) + header + buf.getvalue()


@pytest.fixture(scope="module")
def fake(tmp_path_factory):
    tmp = tmp_path_factory.mktemp("fake")
    image, offsets = disk_image(tmp)
    inst = installer(image)
    package = crx(inst)
    return {"image": image, "offsets": offsets, "installer": inst, "crx": package}


# --- a local server -------------------------------------------------------------------------


class Server:
    """Serves /update (POST, records the body) and package files (GET) on 127.0.0.1."""

    def __init__(self):
        self.update_reply: dict = {}
        self.posted: list[dict] = []
        self.files: dict[str, bytes] = {}
        server = self

        class Handler(BaseHTTPRequestHandler):
            def log_message(self, *args):
                pass

            def do_POST(self):
                body = self.rfile.read(int(self.headers["Content-Length"]))
                server.posted.append(json.loads(body))
                data = b")]}'" + json.dumps(server.update_reply).encode()
                self.send_response(200)
                self.send_header("Content-Length", str(len(data)))
                self.end_headers()
                self.wfile.write(data)

            def do_GET(self):
                if self.path == "/moved":
                    self.send_response(302)
                    self.send_header("Location", "/pkg")
                    self.send_header("Content-Length", "0")
                    self.end_headers()
                    return
                data = server.files.get(self.path)
                if data is None:
                    self.send_response(404)
                    self.send_header("Content-Length", "0")
                    self.end_headers()
                    return
                self.send_response(200)
                self.send_header("Content-Length", str(len(data)))
                self.end_headers()
                self.wfile.write(data)

        self.httpd = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        self.url = f"http://127.0.0.1:{self.httpd.server_port}"
        threading.Thread(target=self.httpd.serve_forever, daemon=True).start()


@pytest.fixture
def server(monkeypatch):
    s = Server()
    monkeypatch.setattr(constants, "UPDATE_URL", s.url + "/update")
    yield s
    s.httpd.shutdown()
    s.httpd.server_close()


def ok_reply(package_bytes: bytes, codebases=("https://dl.example/a/", "http://dl.example/a/")):
    return {
        "response": {
            "app": [
                {
                    "appid": constants.CLIENT_UPDATE_APP_ID,
                    "status": "ok",
                    "updatecheck": {
                        "status": "ok",
                        "urls": {"url": [{"codebase": c} for c in codebases]},
                        "manifest": {
                            "version": VERSION,
                            "packages": {
                                "package": [
                                    {
                                        "name": "pkg.crx3",
                                        "size": len(package_bytes),
                                        "hash_sha256": hashlib.sha256(package_bytes)
                                        .hexdigest()
                                        .upper(),
                                    }
                                ]
                            },
                        },
                    },
                }
            ]
        }
    }


NOUPDATE = {"response": {"app": [{"status": "ok", "updatecheck": {"status": "noupdate"}}]}}


def package_for(server, data: bytes, paths=("/pkg",)) -> gf.Package:
    server.files["/pkg"] = data
    return gf.Package(
        version=VERSION,
        urls=tuple(server.url + p for p in paths),
        size=len(data),
        sha256=hashlib.sha256(data).hexdigest(),
    )


# --- 1. ask ---------------------------------------------------------------------------------


def test_request_asks_for_the_full_package_of_the_client():
    app = json.loads(gf.update_request(None))["request"]["app"][0]
    assert app["appid"] == "{47B07D71-505D-4665-AFD4-4972A30C6530}"
    assert app["brand"] == "GGLS"
    assert app["ap"] == "beta,ecs=2,"
    assert app["version"] == "0.0.0.0"
    assert app["updatecheck"] == {}


def test_request_sends_the_installed_version():
    app = json.loads(gf.update_request("26.11.1000.0"))["request"]["app"][0]
    assert app["version"] == "26.11.1000.0"


def test_request_carries_nothing_identifying():
    """Nothing personal goes to the update server."""
    text = gf.update_request(None).decode().lower()
    for word in ("email", "token", "userid", "machineid", "requestid", "sessionid", "cohort"):
        assert word not in text


def test_check_strips_the_prefix_and_keeps_only_https_urls(server, fake):
    server.update_reply = ok_reply(fake["crx"])
    package = gf.check()
    assert package == gf.Package(
        version=VERSION,
        urls=("https://dl.example/a/pkg.crx3",),
        size=len(fake["crx"]),
        sha256=hashlib.sha256(fake["crx"]).hexdigest(),  # lowercased
    )
    assert server.posted[0]["request"]["app"][0]["ap"] == "beta,ecs=2,"


def test_check_returns_none_for_noupdate(server):
    server.update_reply = NOUPDATE
    assert gf.check("26.11.1167.1") is None
    assert server.posted[0]["request"]["app"][0]["version"] == "26.11.1167.1"


@pytest.mark.parametrize(
    "reply",
    [
        {"response": {"app": [{"updatecheck": {"status": "error-unknownApplication"}}]}},
        {"response": {"app": []}},
        {"nothing": True},
    ],
)
def test_check_rejects_other_replies(server, reply):
    server.update_reply = reply
    with pytest.raises(gf.GoogleFilesError, match="update check"):
        gf.check()


def test_check_refuses_a_package_without_https_urls(server, fake):
    server.update_reply = ok_reply(fake["crx"], codebases=("http://dl.example/a/",))
    with pytest.raises(gf.GoogleFilesError, match="HTTPS"):
        gf.check()


# --- 2. fetch -------------------------------------------------------------------------------


def test_download_checks_size_and_hash(server, fake, tmp_path):
    package = package_for(server, fake["crx"])
    seen = []
    gf.download(package, tmp_path / "p.crx3", lambda done, total: seen.append((done, total)))
    assert (tmp_path / "p.crx3").read_bytes() == fake["crx"]
    assert seen[-1] == (len(fake["crx"]), len(fake["crx"]))


def test_download_follows_redirects(server, fake, tmp_path):
    package = package_for(server, fake["crx"], paths=("/moved",))
    gf.download(package, tmp_path / "p.crx3")
    assert (tmp_path / "p.crx3").read_bytes() == fake["crx"]


def test_download_tries_the_next_mirror(server, fake, tmp_path):
    server.files["/corrupt"] = b"x" * len(fake["crx"])
    package = package_for(server, fake["crx"], paths=("/missing", "/corrupt", "/pkg"))
    gf.download(package, tmp_path / "p.crx3")
    assert (tmp_path / "p.crx3").read_bytes() == fake["crx"]


def test_download_fails_when_no_mirror_matches_and_leaves_nothing(server, fake, tmp_path):
    server.files["/corrupt"] = fake["crx"][:-1] + b"!"
    package = package_for(server, fake["crx"], paths=("/missing", "/corrupt"))
    with pytest.raises(gf.GoogleFilesError, match="download failed") as err:
        gf.download(package, tmp_path / "p.crx3")
    assert "/missing" in str(err.value) and "/corrupt" in str(err.value)
    assert not (tmp_path / "p.crx3").exists()


# --- 3. unzip, 4. un-7z ---------------------------------------------------------------------


def test_unpack_installer_takes_the_only_exe(fake, tmp_path):
    (tmp_path / "p.crx3").write_bytes(fake["crx"])
    exe = gf.unpack_installer(tmp_path / "p.crx3", tmp_path)
    assert exe.name == f"HPE-{VERSION}-CIP.exe"
    assert exe.read_bytes() == fake["installer"]


def test_unpack_installer_rejects_a_package_without_one(tmp_path):
    (tmp_path / "p.crx3").write_bytes(crx(b"x")[:-10])  # truncated: not a zip
    with pytest.raises(gf.GoogleFilesError, match="package"):
        gf.unpack_installer(tmp_path / "p.crx3", tmp_path)


def test_find_7z_archives_skips_signatures_with_a_bad_header(fake, tmp_path):
    path = tmp_path / "i.exe"
    path.write_bytes(fake["installer"])
    offsets = gf.find_7z_archives(path)
    assert len(offsets) == 2  # the stray signature in the stub isn't one
    data = fake["installer"]
    assert all(data[o : o + 6] == gf.SEVENZIP_SIGNATURE for o in offsets)
    assert data.index(gf.SEVENZIP_SIGNATURE) not in offsets


def test_extract_image_finds_it_in_the_second_archive(fake, tmp_path):
    path = tmp_path / "i.exe"
    path.write_bytes(fake["installer"])
    image = gf.extract(path, tmp_path / "x", [gf.IMAGE_PATH])[gf.IMAGE_PATH]
    assert image == tmp_path / "x" / gf.IMAGE_PATH
    assert image.read_bytes() == fake["image"]
    # Only the image: the other members stay in the archive.
    assert not (tmp_path / "x/service").exists()
    assert not (tmp_path / "x/emulator/avd/bios.rom").exists()


def test_extract_takes_several_paths_and_only_those(fake, tmp_path):
    path = tmp_path / "i.exe"
    path.write_bytes(fake["installer"])
    wanted = [gf.IMAGE_PATH, "service/content/LoadingIndicator.mp4"]
    got = gf.extract(path, tmp_path / "x", wanted)
    assert got == {p: tmp_path / "x" / p for p in wanted}
    assert got["service/content/LoadingIndicator.mp4"].read_bytes() == LOADING_BYTES
    assert not (tmp_path / "x/service/content/SplashScreenLogo.mp4").exists()
    assert not (tmp_path / "x/service/Service.exe").exists()


def test_extract_takes_paths_from_different_archives(tmp_path):
    path = tmp_path / "i.exe"
    path.write_bytes(b"MZ" + seven_zip({"a/one": b"1"}) + seven_zip({"b/two": b"2"}))
    got = gf.extract(path, tmp_path / "x", ["a/one", "b/two"])
    assert got["a/one"].read_bytes() == b"1" and got["b/two"].read_bytes() == b"2"


def test_extract_names_whats_missing(fake, tmp_path):
    path = tmp_path / "i.exe"
    path.write_bytes(fake["installer"])
    with pytest.raises(gf.GoogleFilesError, match="no archive holds service/content/nope.mp4"):
        gf.extract(path, tmp_path / "x", [gf.IMAGE_PATH, "service/content/nope.mp4"])


def test_the_splash_videos_are_kept():
    assert [path for path, _ in gf.CLIENT_FILES] == [
        "service/content/SplashScreenLogo.mp4",
        "service/content/LoadingIndicator.mp4",
    ]
    assert set(gf.KEPT) == set(EXPECTED)


def test_extract_image_fails_without_it(tmp_path):
    path = tmp_path / "i.exe"
    path.write_bytes(b"MZ" + seven_zip({"other.txt": b"hi"}))
    with pytest.raises(gf.GoogleFilesError, match="no archive holds"):
        gf.extract(path, tmp_path / "x", [gf.IMAGE_PATH])


# --- 5. locate, 6. dump ---------------------------------------------------------------------


@pytest.fixture
def image_file(fake, tmp_path):
    path = tmp_path / "aggregate.img"
    path.write_bytes(fake["image"])
    return path


def test_partition_offsets_follow_gpt_and_lp_metadata(fake, image_file):
    assert gf.partition_offsets(image_file, {"system_a", "product_a"}) == fake["offsets"]


def test_partition_offsets_ignore_empty_b_slots(image_file):
    gf.partition_offsets(image_file, {"system_a"})  # system_b (no extents) is in the table


def test_partition_offsets_name_missing_partitions(image_file):
    with pytest.raises(gf.GoogleFilesError, match="vendor_a"):
        gf.partition_offsets(image_file, {"system_a", "vendor_a"})


def test_partition_offsets_reject_a_wanted_empty_partition(image_file):
    with pytest.raises(gf.GoogleFilesError, match="system_b has 0 extents"):
        gf.partition_offsets(image_file, {"system_b"})


def test_partition_offsets_reject_an_extent_index_outside_the_table(image_file):
    data = bytearray(image_file.read_bytes())
    entry = data.index(b"system_a".ljust(36, b"\0"))
    struct.pack_into("<I", data, entry + 40, 7)  # first extent: the table holds 2
    image_file.write_bytes(data)
    with pytest.raises(gf.GoogleFilesError, match="extent 7 isn't in the table"):
        gf.partition_offsets(image_file, {"system_a"})


def test_partition_offsets_reject_a_non_gpt_file(tmp_path):
    (tmp_path / "x.img").write_bytes(b"\0" * 4096)
    with pytest.raises(gf.GoogleFilesError, match="GPT"):
        gf.partition_offsets(tmp_path / "x.img", {"system_a"})


def test_dump_reads_a_file_from_ext4_at_an_offset(fake, image_file, tmp_path):
    dest = tmp_path / "pcs.apk"
    path = "/priv-app/PlayClientServicePrebuilt/PlayClientServicePrebuilt.apk"
    gf.dump(image_file, fake["offsets"]["product_a"], path, dest)
    assert dest.read_bytes() == PCS_BYTES


def test_dump_fails_for_a_missing_file_although_debugfs_exits_0(fake, image_file, tmp_path):
    with pytest.raises(gf.GoogleFilesError, match="/no/such.jar"):
        gf.dump(image_file, fake["offsets"]["system_a"], "/no/such.jar", tmp_path / "x")


# --- the whole run --------------------------------------------------------------------------


@pytest.fixture
def offered(server, fake, monkeypatch):
    """check() offers the fake package over plain HTTP, and records what it was asked."""
    package = package_for(server, fake["crx"])
    asked = []

    def check(current=None):
        asked.append(current)
        return None if current == VERSION else package

    monkeypatch.setattr(gf, "check", check)
    return asked


def test_fetch_keeps_the_files_and_their_record(offered, tmp_path):
    dest, work = tmp_path / "google", tmp_path / "cache"
    assert gf.fetch(dest, work) == (VERSION, True)
    for name, data in EXPECTED.items():
        assert (dest / name).read_bytes() == data
    record = json.loads((dest / gf.VERSION_FILE).read_text())
    assert record["version"] == VERSION
    assert record["files"] == {n: hashlib.sha256(d).hexdigest() for n, d in EXPECTED.items()}
    assert sorted(p.name for p in dest.iterdir()) == sorted([*EXPECTED, gf.VERSION_FILE])
    assert list(work.iterdir()) == []  # the temporary folder is gone
    assert offered == [None]


def test_fetch_again_asks_with_the_installed_version_and_keeps_the_files(offered, tmp_path):
    dest, work = tmp_path / "google", tmp_path / "cache"
    gf.fetch(dest, work)
    assert gf.fetch(dest, work) == (VERSION, False)
    assert offered == [None, VERSION]


def test_fetch_redownloads_when_a_kept_file_was_damaged(offered, tmp_path):
    dest, work = tmp_path / "google", tmp_path / "cache"
    gf.fetch(dest, work)
    (dest / "app-inputmapping.jar").write_bytes(b"damaged")
    assert gf.fetch(dest, work) == (VERSION, True)
    assert offered == [None, None]
    assert (dest / "app-inputmapping.jar").read_bytes() == INPUTMAPPING_BYTES


def test_fetch_cleans_up_after_a_failure(server, fake, monkeypatch, tmp_path):
    bad = gf.Package(VERSION, (server.url + "/missing",), 10, "0" * 64)
    monkeypatch.setattr(gf, "check", lambda current=None: bad)
    with pytest.raises(gf.GoogleFilesError):
        gf.fetch(tmp_path / "google", tmp_path / "cache")
    assert list((tmp_path / "cache").iterdir()) == []
    assert not (tmp_path / "google").exists()


def test_fetch_checks_free_space_first(offered, monkeypatch, tmp_path):
    usage = shutil.disk_usage(tmp_path)._replace(free=100 << 20)
    monkeypatch.setattr(gf.shutil, "disk_usage", lambda path: usage)
    with pytest.raises(gf.GoogleFilesError, match="not enough free space"):
        gf.fetch(tmp_path / "google", tmp_path / "cache")


def test_fetch_without_any_package_offered_fails(monkeypatch, tmp_path):
    monkeypatch.setattr(gf, "check", lambda current=None: None)
    with pytest.raises(gf.GoogleFilesError, match="no package"):
        gf.fetch(tmp_path / "google", tmp_path / "cache")


def test_installed_version_needs_every_file_intact(offered, tmp_path):
    dest = tmp_path / "google"
    assert gf.installed_version(dest) is None
    gf.fetch(dest, tmp_path / "cache")
    assert gf.installed_version(dest) == VERSION
    (dest / "PlayClientServicePrebuilt.apk").unlink()
    assert gf.installed_version(dest) is None


def test_a_record_from_before_the_splash_videos_is_fetched_again(offered, tmp_path):
    """An install from before the videos were kept counts as not installed, so the next
    download brings them, even though the version hasn't changed."""
    dest, work = tmp_path / "google", tmp_path / "cache"
    gf.fetch(dest, work)
    record = json.loads((dest / gf.VERSION_FILE).read_text())
    for name in ("SplashScreenLogo.mp4", "LoadingIndicator.mp4"):
        del record["files"][name]
        (dest / name).unlink()
    (dest / gf.VERSION_FILE).write_text(json.dumps(record))
    assert gf.installed_version(dest) is None
    assert gf.fetch(dest, work) == (VERSION, True)
    assert (dest / "LoadingIndicator.mp4").read_bytes() == LOADING_BYTES


def test_default_dirs_follow_xdg(monkeypatch, tmp_path):
    monkeypatch.setenv("XDG_DATA_HOME", str(tmp_path / "data"))
    assert gf.default_dir() == tmp_path / "data/recess/android/google"


def test_debugfs_is_found_in_sbin_without_it_on_path(monkeypatch):
    monkeypatch.setenv("PATH", "/nonexistent")
    assert gf.debugfs().endswith("/debugfs")


def test_missing_debugfs_says_what_to_install(monkeypatch):
    monkeypatch.setattr(gf.shutil, "which", lambda name, path=None: None)
    with pytest.raises(gf.GoogleFilesError, match="install e2fsprogs"):
        gf.debugfs()
