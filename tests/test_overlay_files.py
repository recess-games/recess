"""The overlay's files: checking the image, staging, and installing into a fake root.

The system image is a real EROFS one (mkfs.erofs), so dump.erofs is exercised as in setup."""

import hashlib
import json
import os
import shutil
import subprocess
from pathlib import Path

import pytest

from recess.android import google_files, overlay
from recess.android.waydroid import Status, WaydroidError

needs_tools = pytest.mark.skipif(
    any(shutil.which(t) is None for t in ("mkfs.erofs", "dump.erofs")),
    reason="needs erofs-utils",
)

BUILD_PROP = "ro.build.version.release=17\nro.build.version.sdk=37\n"


# --- the image -------------------------------------------------------------------------------


def make_tree(root: Path, tree: dict[str, bytes]) -> Path:
    for rel, data in tree.items():
        path = root / rel.lstrip("/")
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
    return root


def make_images(folder: Path, recess: str | None = str(overlay.MIN_IMAGE)) -> Path:
    """A system.img whose build.prop says ro.recess.image=`recess` (None: not our image)."""
    folder.mkdir(parents=True, exist_ok=True)
    prop = BUILD_PROP + (f"ro.recess.image={recess}\n" if recess is not None else "")
    system = make_tree(folder / "system-root", {"/system/build.prop": prop.encode()})
    subprocess.run(
        ["mkfs.erofs", str(folder / "system.img"), str(system)],
        check=True,
        capture_output=True,
    )
    shutil.rmtree(system)
    return folder


@pytest.fixture(scope="module")
def images(tmp_path_factory):
    if shutil.which("mkfs.erofs") is None:
        pytest.skip("needs erofs-utils")
    return make_images(tmp_path_factory.mktemp("images"))


def write_cfg(path: Path, images: Path, mount_overlays="True") -> Path:
    path.write_text(
        f"[waydroid]\narch = x86_64\nimages_path = {images}\nmount_overlays = {mount_overlays}\n"
    )
    return path


@pytest.fixture
def waydroid(monkeypatch):
    """Waydroid installed, with its session stopped (set .running to start it)."""

    class State:
        running = False

    state = State()
    real_which = shutil.which
    monkeypatch.setattr(
        overlay.shutil,
        "which",
        lambda n: "/usr/bin/waydroid" if n == "waydroid" else real_which(n),
    )
    monkeypatch.setattr(
        overlay.waydroid,
        "status",
        lambda: Status("RUNNING" if state.running else "STOPPED", "STOPPED", None, True),
    )
    return state


@needs_tools
def test_read_image_file_reads_from_the_image(images):
    data = overlay.read_image_file(images / "system.img", "/system/build.prop")
    assert data.decode() == f"{BUILD_PROP}ro.recess.image={overlay.MIN_IMAGE}\n"


@needs_tools
def test_read_image_file_fails_for_a_missing_file(images):
    with pytest.raises(overlay.OverlayError, match="couldn't read /no/such"):
        overlay.read_image_file(images / "system.img", "/no/such")


@needs_tools
def test_read_image_file_rejects_other_filesystems(tmp_path):
    (tmp_path / "x.img").write_bytes(b"\0" * 4096)
    with pytest.raises(overlay.OverlayError, match="couldn't read"):
        overlay.read_image_file(tmp_path / "x.img", "/a")


@needs_tools
def test_read_image_file_names_the_missing_tool(images, monkeypatch):
    def run(*a, **k):
        raise FileNotFoundError

    monkeypatch.setattr(overlay.subprocess, "run", run)
    with pytest.raises(overlay.OverlayError, match="install erofs-utils"):
        overlay.read_image_file(images / "system.img", "/system/build.prop")


@needs_tools
def test_check_waydroid_accepts_our_image(images, waydroid, tmp_path):
    overlay.check_waydroid(write_cfg(tmp_path / "w.cfg", images))


@needs_tools
def test_check_waydroid_accepts_a_newer_image(waydroid, tmp_path):
    images = make_images(tmp_path / "newer", recess=str(overlay.MIN_IMAGE + 1))
    overlay.check_waydroid(write_cfg(tmp_path / "w.cfg", images))


def test_check_waydroid_needs_waydroid(monkeypatch, tmp_path):
    monkeypatch.setattr(overlay.shutil, "which", lambda n: None)
    with pytest.raises(overlay.OverlayError, match="isn't installed"):
        overlay.check_waydroid(tmp_path / "w.cfg")


def test_check_waydroid_needs_its_config(waydroid, tmp_path):
    with pytest.raises(overlay.OverlayError, match="waydroid init"):
        overlay.check_waydroid(tmp_path / "missing.cfg")


def test_check_waydroid_needs_overlays_on(images, waydroid, tmp_path):
    cfg = write_cfg(tmp_path / "w.cfg", images, mount_overlays="False")
    with pytest.raises(overlay.OverlayError, match="overlays are off"):
        overlay.check_waydroid(cfg)


def test_check_waydroid_needs_the_images(waydroid, tmp_path):
    cfg = write_cfg(tmp_path / "w.cfg", tmp_path / "nowhere")
    with pytest.raises(overlay.OverlayError, match="system.img not found"):
        overlay.check_waydroid(cfg)


@needs_tools
def test_check_waydroid_refuses_while_the_session_runs(images, waydroid, tmp_path):
    waydroid.running = True
    with pytest.raises(overlay.OverlayError, match="session stop"):
        overlay.check_waydroid(write_cfg(tmp_path / "w.cfg", images))


@needs_tools
@pytest.mark.parametrize("recess", [None, "", "x", "0"])
def test_check_waydroid_refuses_other_images_and_says_how_to_get_ours(waydroid, tmp_path, recess):
    images = make_images(tmp_path / "other", recess=recess)
    with pytest.raises(overlay.OverlayError, match="another Android image") as err:
        overlay.check_waydroid(write_cfg(tmp_path / "w.cfg", images))
    assert overlay.IMAGE_COMMAND in str(err.value)


@needs_tools
def test_check_waydroid_refuses_an_older_image_of_ours(waydroid, tmp_path, images, monkeypatch):
    have = overlay.MIN_IMAGE
    monkeypatch.setattr(overlay, "MIN_IMAGE", have + 1)
    expected = f"version {have} of Recess's.*version {have + 1} or newer"
    with pytest.raises(overlay.OverlayError, match=expected):
        overlay.check_waydroid(write_cfg(tmp_path / "w.cfg", images))


@needs_tools
def test_a_failing_waydroid_status_is_an_overlay_error(tmp_path, monkeypatch, images):
    def status():
        raise WaydroidError("`waydroid status` didn't answer")

    monkeypatch.setattr(overlay.shutil, "which", lambda n: "/usr/bin/" + n)
    monkeypatch.setattr(overlay.waydroid, "status", status)
    with pytest.raises(overlay.OverlayError, match="didn't answer"):
        overlay.check_waydroid(write_cfg(tmp_path / "w.cfg", images))


# --- staging --------------------------------------------------------------------------------

GOOGLE = {
    "PlayClientServicePrebuilt.apk": b"pcs",
    "app-inputmapping.jar": b"inputmapping",
    "app-playeventsservice.jar": b"events",
}
# Kept by the same download, for the store's splash: never part of the overlay.
SPLASH = {"SplashScreenLogo.mp4": b"logo", "LoadingIndicator.mp4": b"loading"}


@pytest.fixture
def google_dir(tmp_path):
    folder = tmp_path / "google"
    folder.mkdir()
    kept = GOOGLE | SPLASH
    for name, data in kept.items():
        (folder / name).write_bytes(data)
    record = {
        "version": "26.11.1167.1",
        "files": {n: hashlib.sha256(d).hexdigest() for n, d in kept.items()},
    }
    (folder / google_files.VERSION_FILE).write_text(json.dumps(record))
    return folder


@pytest.fixture
def adb_home(tmp_path, monkeypatch):
    home = tmp_path / "android"
    home.mkdir()
    (home / "adbkey.pub").write_bytes(b"QAAAAKEY user@host")
    monkeypatch.setenv("ANDROID_USER_HOME", str(home))
    return home


@pytest.fixture
def staged(tmp_path, google_dir, adb_home):
    dest = tmp_path / "staged"
    dest.mkdir()
    overlay.stage(dest, google_dir)
    return dest


def test_stage_writes_every_listed_file_and_nothing_else(staged):
    found = sorted(str(p.relative_to(staged)) for p in staged.rglob("*") if p.is_file())
    assert found == sorted(p for p, _ in overlay.FILES)


def test_the_splash_videos_stay_out_of_android(staged):
    assert not [p for p in staged.rglob("*.mp4")]


def test_stage_takes_googles_files_from_the_download(staged):
    for path, source in overlay.FILES:
        if source == "google":
            assert (staged / path).read_bytes() == GOOGLE[path.rsplit("/", 1)[-1]]


def test_stage_installs_the_users_adb_key_with_a_newline(staged):
    assert (staged / "adb_keys").read_bytes() == b"QAAAAKEY user@host\n"


def test_stage_needs_googles_files(tmp_path, adb_home):
    with pytest.raises(overlay.OverlayError, match="android download"):
        overlay.stage(tmp_path / "s", tmp_path / "empty")


def test_stage_needs_intact_google_files(tmp_path, google_dir, adb_home):
    (google_dir / "app-inputmapping.jar").write_bytes(b"changed")
    with pytest.raises(overlay.OverlayError, match="android download"):
        overlay.stage(tmp_path / "s", google_dir)


def test_without_an_adb_key_the_rest_is_staged(tmp_path, google_dir, monkeypatch):
    """adb is only for debugging: nobody needs it installed."""
    monkeypatch.setenv("ANDROID_USER_HOME", str(tmp_path / "none"))
    assert overlay.adb_public_key() is None
    dest = tmp_path / "staged"
    overlay.stage(dest, google_dir)
    found = {str(p.relative_to(dest)) for p in dest.rglob("*") if p.is_file()}
    assert found == {p for p, _ in overlay.FILES} - {"adb_keys"}


def test_googles_files_are_ones_the_download_keeps():
    for path, source in overlay.FILES:
        if source == "google":
            assert Path(path).name in {name for _, _, name in google_files.WANTED}


# --- installing into a root -----------------------------------------------------------------


def overlay_dir(root: Path) -> Path:
    return root / overlay.OVERLAY_DIR


def record(root: Path) -> list[str]:
    return json.loads((root / overlay.RECORD).read_text())["files"]


@pytest.fixture
def root(tmp_path):
    """A fresh Waydroid: the overlay folder with its two empty top-level folders."""
    r = tmp_path / "root"
    (overlay_dir(r) / "system").mkdir(parents=True)
    (overlay_dir(r) / "vendor").mkdir()
    return r


def test_install_copies_each_file_with_its_mode(staged, root):
    overlay.install(staged, root)
    for path, _ in overlay.FILES:
        dest = overlay_dir(root) / path
        assert dest.read_bytes() == (staged / path).read_bytes()
        assert dest.stat().st_mode & 0o777 == 0o644, path
    for folder in (overlay_dir(root) / "system/priv-app", overlay_dir(root) / "system/framework"):
        assert folder.stat().st_mode & 0o777 == 0o755


def test_install_records_what_it_installed(staged, root):
    overlay.install(staged, root)
    assert sorted(record(root)) == sorted(p for p, _ in overlay.FILES)
    assert (root / overlay.RECORD).stat().st_mode & 0o777 == 0o644


def test_install_leaves_no_temporary_files(staged, root):
    overlay.install(staged, root)
    assert not [p for p in overlay_dir(root).rglob("*") if "recess-tmp" in p.name]


def test_install_twice_replaces_its_own_files(staged, root):
    overlay.install(staged, root)
    (staged / "adb_keys").write_bytes(b"other key\n")
    overlay.install(staged, root)
    assert (overlay_dir(root) / "adb_keys").read_bytes() == b"other key\n"


def test_install_refuses_files_that_arent_ours_and_writes_nothing(staged, root):
    taken = overlay_dir(root) / "system/framework/app-inputmapping.jar"
    taken.parent.mkdir(parents=True)
    taken.write_text("the user's own")
    (overlay_dir(root) / "adb_keys").symlink_to("/nowhere")
    with pytest.raises(overlay.OverlayError, match="aren't from Recess") as err:
        overlay.install(staged, root)
    assert "app-inputmapping.jar" in str(err.value) and "adb_keys" in str(err.value)
    assert taken.read_text() == "the user's own"
    assert not (overlay_dir(root) / "system/priv-app").exists()
    assert not (root / overlay.RECORD).exists()


def test_install_refuses_an_incomplete_staged_folder_and_writes_nothing(staged, root):
    (staged / "system/framework/app-inputmapping.jar").unlink()
    with pytest.raises(overlay.OverlayError, match="staged system/framework/app-inputmapping.jar"):
        overlay.install(staged, root)
    assert not (overlay_dir(root) / "system/framework").exists()


def test_install_without_an_adb_key_drops_the_one_from_before(staged, root):
    overlay.install(staged, root)
    (staged / "adb_keys").unlink()
    overlay.install(staged, root)
    assert not (overlay_dir(root) / "adb_keys").exists()
    assert "adb_keys" not in record(root) and len(record(root)) == len(overlay.FILES) - 1


def test_install_never_follows_a_symlink_out_of_the_staged_folder(staged, root, tmp_path):
    secret = tmp_path / "secret"
    secret.write_text("root-only")
    (staged / "adb_keys").unlink()
    (staged / "adb_keys").symlink_to(secret)
    with pytest.raises(overlay.OverlayError, match="symlink"):
        overlay.install(staged, root)


def test_install_never_follows_a_symlinked_folder_out_of_the_staged_folder(staged, root, tmp_path):
    elsewhere = tmp_path / "elsewhere"
    shutil.copytree(staged / "system/framework", elsewhere)
    shutil.rmtree(staged / "system/framework")
    (staged / "system/framework").symlink_to(elsewhere)
    with pytest.raises(overlay.OverlayError, match="symlink"):
        overlay.install(staged, root)


def test_install_refuses_a_staged_folder_in_place_of_a_file(staged, root):
    (staged / "adb_keys").unlink()
    (staged / "adb_keys").mkdir()
    with pytest.raises(overlay.OverlayError, match="staged adb_keys"):
        overlay.install(staged, root)


def test_install_deletes_files_an_older_version_installed(staged, root):
    old = overlay_dir(root) / "system/etc/init/recess-old.rc"
    old.parent.mkdir(parents=True)
    old.write_text("old")
    gone = overlay_dir(root) / "system/old-folder/x.xml"
    gone.parent.mkdir()
    gone.write_text("old")
    (root / overlay.RECORD).parent.mkdir(parents=True)
    (root / overlay.RECORD).write_text(
        json.dumps({"files": ["system/etc/init/recess-old.rc", "system/old-folder/x.xml"]})
    )
    overlay.install(staged, root)
    assert not old.exists() and not gone.parent.exists()
    assert "system/etc/init/recess-old.rc" not in record(root)


def test_remove_deletes_exactly_the_recorded_files(staged, root):
    mine = overlay_dir(root) / "system/etc/init/users-own.rc"
    overlay.install(staged, root)
    mine.parent.mkdir(parents=True)
    mine.write_text("keep")
    overlay.remove(root)
    assert mine.read_text() == "keep"
    left = sorted(str(p.relative_to(overlay_dir(root))) for p in overlay_dir(root).rglob("*"))
    assert left == [
        "system",
        "system/etc",
        "system/etc/init",
        "system/etc/init/users-own.rc",
        "vendor",
    ]
    assert not (root / overlay.RECORD).exists()
    assert not (root / overlay.RECORD).parent.exists()


def test_remove_leaves_a_fresh_waydroid_overlay(staged, root):
    overlay.install(staged, root)
    overlay.remove(root)
    assert sorted(p.name for p in overlay_dir(root).iterdir()) == ["system", "vendor"]
    assert not any((overlay_dir(root) / "system").iterdir())
    assert not any((overlay_dir(root) / "vendor").iterdir())


def test_remove_with_nothing_installed_does_nothing(root):
    overlay.remove(root)
    assert sorted(p.name for p in overlay_dir(root).iterdir()) == ["system", "vendor"]


@pytest.mark.parametrize("bad", ["/etc/passwd", "../../etc/passwd", "system/../../x", "a//b", ""])
def test_remove_ignores_record_entries_outside_the_overlay(root, tmp_path, bad):
    victim = tmp_path / "victim"
    victim.write_text("x")
    (root / overlay.RECORD).parent.mkdir(parents=True)
    (root / overlay.RECORD).write_text(json.dumps({"files": [bad, str(victim)]}))
    assert overlay._read_record(root / overlay.RECORD) == []
    overlay.remove(root)
    assert victim.exists()


def test_a_broken_record_counts_as_empty(root):
    (root / overlay.RECORD).parent.mkdir(parents=True)
    for text in ["not json", "[]", '{"files": "adb_keys"}', '{"files": [1, null]}']:
        (root / overlay.RECORD).write_text(text)
        assert overlay._read_record(root / overlay.RECORD) == []


def test_install_works_as_the_real_root_layout(staged, root):
    """Paths are relative to `root`: nothing outside it is touched."""
    overlay.install(staged, root)
    assert {p.name for p in root.iterdir()} == {"var"}
    assert set(os.listdir(root / "var/lib")) == {"recess", "waydroid"}
