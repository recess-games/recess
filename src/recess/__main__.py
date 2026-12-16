"""The `recess` command."""

import argparse
import hashlib
import logging
import os
import subprocess
import sys
import tempfile
import time
import webbrowser
from pathlib import Path

from PySide6.QtCore import QLockFile, Qt, QTimer
from PySide6.QtWidgets import QApplication, QMessageBox, QWidget

from recess.android import container, google_files, host_setup, overlay
from recess.android.agent import AgentError
from recess.android.waydroid import WaydroidError
from recess.core import (
    credentials,
    files,
    machine,
    oauth,
    state,
    tier,
    token_endpoint,
)
from recess.core.credentials import Credentials
from recess.core.display import Size, native
from recess.core.http import RequestError
from recess.core.logs import log_level
from recess.core.oauth import LoginError, LoginSession
from recess.core.tokens import SignInRequired, TokenProvider
from recess.host import client, games
from recess.host.client import DaemonError
from recess.host.pcs import Disconnected
from recess.host.pcs_host import AndroidState, Session
from recess.proto.defs.play.games.battlestar.service.v1.proto import ipc_pb2
from recess.store import screens
from recess.store.session import StoreSession
from recess.store.splash import Splash

DESKTOP_ID = "recess"  # the name of data/recess.desktop

# The store's page loads once Waydroid has settled, or after this long without news of it.
STORE_LOAD_FALLBACK_MS = 20_000


def cmd_login(args: argparse.Namespace) -> int:
    with oauth.open_listener() as server:
        session = LoginSession.create(server.server_port)
        url = oauth.build_auth_url(session)

        if args.no_browser or not webbrowser.open(url):
            print(f"Open this URL in your browser: {url}", file=sys.stderr)
        print("Waiting for sign-in...", file=sys.stderr)

        code = oauth.wait_for_code(server, session.state)

    tokens = token_endpoint.exchange_code(code, session.redirect_uri, session.verifier)
    if tokens.refresh_token is None or tokens.id_token is None:
        raise LoginError("Google's response did not return a refresh token or id token")

    email = credentials.email_from_id_token(tokens.id_token)
    credentials.save(Credentials(email=email, refresh_token=tokens.refresh_token))
    print(f"Signed in as {email}")
    return 0


def cmd_whoami(args: argparse.Namespace) -> int:
    creds = credentials.load()
    if creds is None:
        print("Not signed in", file=sys.stderr)
        return 1

    if args.refresh:
        access_token = TokenProvider(creds).access_token(force=True)
        print(
            f"new access token: (sha256 {hashlib.sha256(access_token.encode()).hexdigest()[:12]})",
            file=sys.stderr,
        )

    print(creds.email)
    return 0


def cmd_logout(args: argparse.Namespace) -> int:
    credentials.delete()
    print("Signed out")
    return 0


def cmd_store(args: argparse.Namespace) -> int:
    creds = credentials.load()
    if creds is None:
        return _fail(args, "Not signed in. Run `recess login` first.")

    # Two stores can't share the web profile.
    runtime = files.runtime_dir()
    runtime.mkdir(mode=0o700, parents=True, exist_ok=True)
    lock = QLockFile(str(runtime / "store.lock"))
    lock.setStaleLockTime(0)  # or it expires after 30 s
    if not lock.tryLock(0):
        return _fail(args, "The store is already open.")

    m = machine.read_machine()
    t = tier.assess(m)

    if args.devtools:
        os.environ["QTWEBENGINE_REMOTE_DEBUGGING"] = f"127.0.0.1:{args.devtools}"
    app = QApplication(sys.argv)
    app.setDesktopFileName(DESKTOP_ID)
    splash = Splash(google_files.default_dir())
    splash.show()
    session = StoreSession(
        email=creds.email,
        tokens=TokenProvider(creds),
        windows_id=state.ensure_windows_id(),
        machine=m,
        tier=t,
        lang="en",  # TODO: Handle device locale
        app=app,
        # What Android said last time; the session follows what it says this time.
        houdini_support=machine.has_houdini(m.arch, state.load().arm_translation),
        data_dir=files.data_dir(),
    )
    session.window.loadFinished.connect(
        lambda ok: splash.finish(), Qt.ConnectionType.SingleShotConnection
    )
    if not container.is_set_up():
        session.window.loadFinished.connect(
            lambda ok: _warn(session.window, container.SETUP_NEEDED),
            Qt.ConnectionType.SingleShotConnection,
        )
    session.android.start()  # starts the daemon if need be, and with it Android
    QTimer.singleShot(STORE_LOAD_FALLBACK_MS, session.load_page)
    session.refresher.start()
    code = app.exec()
    session.refresher.stop()
    session.android.stop()
    del session.window
    return code


def cmd_android_setup(args: argparse.Namespace) -> int:
    """Check Waydroid's image, get Google's files, stage the overlay, then one root step that
    installs it with the host setup."""
    overlay.check_waydroid()
    print("Checking for Google's Android files...", file=sys.stderr)
    google_files.fetch(progress=_download_progress)
    work = files.cache_dir()
    work.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="overlay-", dir=work) as staged:
        overlay.stage(Path(staged))
        code = host_setup.run_as_root("install", args.verbose, overlay_from=Path(staged))
    if code == 0:
        print("Recess is set up. Open the store with `recess store`.")
    return code


def cmd_android_remove(args: argparse.Namespace) -> int:
    code = host_setup.run_as_root("remove", args.verbose)
    if code == 0:
        print("Recess setup removed from this machine and Waydroid.")
    return code


def _download_progress(done: int, total: int) -> None:
    """One updating line on stderr: "Downloading: 412/914 MiB (45%)"."""
    mib = 1 << 20
    end = "\n" if done >= total else ""
    print(
        f"\rDownloading: {done // mib}/{total // mib} MiB ({100 * done // total}%)",
        end=end,
        file=sys.stderr,
        flush=True,
    )


def cmd_android_download(args: argparse.Namespace) -> int:
    print("Checking for Google's Android files...", file=sys.stderr)
    version, changed = google_files.fetch(progress=_download_progress)
    where = google_files.default_dir()
    if changed:
        print(f"Google's Android files {version} are in {where}")
    else:
        print(f"Google's Android files are up to date ({version}, in {where})")
    return 0


def cmd_android_status(args: argparse.Namespace) -> int:
    with client.connect() as c:
        status = c.status()
        deadline = time.monotonic() + (args.wait or 0)
        while args.wait and not _settled(status) and time.monotonic() < deadline:
            time.sleep(1)
            status = c.status()
    print(format_android_status(status))
    if not container.is_set_up():
        print(container.SETUP_NEEDED, file=sys.stderr)
    if status.session is Session.FAILED:
        return 1
    return 1 if args.wait and not _ready(status) else 0


def _size(text: str) -> Size:
    """WxH, for --resolution."""
    width, sep, height = text.lower().partition("x")
    if not sep or not width.isdigit() or not height.isdigit():
        raise argparse.ArgumentTypeError(f"not a size like 1920x1080: {text}")
    return Size(int(width), int(height))


def cmd_android_launch(args: argparse.Namespace) -> int:
    """Start an installed game. Android must be up: `android status --wait` first."""
    size = args.resolution or screens.monitor_size()
    display = native(size) if size is not None else None
    return 0 if games.launch(args.package, display=display, window=args.window) else 1


def cmd_android_stop(args: argparse.Namespace) -> int:
    return 0 if games.stop(args.package) else 1


def cmd_android_idle_stop(args: argparse.Namespace) -> int:
    if args.minutes is not None:
        state.set_idle_stop(args.minutes)
    minutes = state.load().idle_stop_minutes
    if minutes:
        print(f"Android stops after {minutes:g} min with no store, game or install using it.")
    else:
        print("Android keeps running until you stop it.")
    return 0


def _ready(state: AndroidState) -> bool:
    return state.connected and state.device_id is not None


def _settled(state: AndroidState) -> bool:
    """Nothing more to wait for: ready, or it won't get there."""
    return _ready(state) or state.session in (Session.FAILED, Session.STOPPED)


def format_android_status(state: AndroidState) -> str:
    session = state.session.value
    if state.session is Session.FAILED and state.error:
        session = f"failed: {state.error}"
    rows = [
        ("Session", session),
        ("PCS", "connected" if state.connected else "not connected"),
        ("Device id", state.device_id or "unknown"),
    ]
    user = state.user
    accounts = [
        f"{a.account_email} ({_account_status(a)})"
        for a in (user.android_accounts.accounts if user else [])
    ]
    installs = [
        f"{s.package_name}: {_install_phase(s)}"
        for s in (user.android_install_sessions.install_sessions if user else [])
    ]
    rows.append(("Accounts", ", ".join(accounts) or "none"))
    rows.append(("Installs", ", ".join(installs) or "none"))
    return "\n".join(f"{name + ':':<11}{value}" for name, value in rows)


def _account_status(account: ipc_pb2.AccountInfo) -> str:
    if account.auth_status == "Ok" and not account.battlestar_consistency_token:
        return "Ok, no store token yet"
    return account.auth_status or "not signed in"


def _install_phase(session: ipc_pb2.AndroidInstallSession) -> str:
    phase = session.WhichOneof("status") or "unknown"
    if phase == "downloading":
        return f"downloading {session.downloading.progress_percentage}%"
    return phase


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="recess")
    parser.add_argument(
        "-v",
        "--verbose",
        action="count",
        default=0,
        help="log more to stderr: -v for info, -vv for debug",
    )
    sub = parser.add_subparsers(dest="command", required=True, metavar="COMMAND")

    login = sub.add_parser("login", help="sign in with a Google account")
    login.add_argument(
        "--no-browser",
        action="store_true",
        help="print the sign-in URL instead of opening a browser",
    )
    login.set_defaults(func=cmd_login)

    whoami = sub.add_parser("whoami", help="show the signed-in account")
    whoami.add_argument(
        "--refresh",
        action="store_true",
        help="also force a new access token (checks the refresh token works)",
    )
    whoami.set_defaults(func=cmd_whoami)

    logout = sub.add_parser("logout", help="sign out")
    logout.set_defaults(func=cmd_logout)

    store = sub.add_parser("store", help="open the store")
    store.add_argument(
        "--devtools",
        metavar="PORT",
        type=int,
        help="open Chromium DevTools on this local port",
    )
    # For data/recess.desktop: shows errors in a window.
    store.add_argument("--launcher", action="store_true", help=argparse.SUPPRESS)
    store.set_defaults(func=cmd_store)

    android = sub.add_parser("android", help="set up and control Android")
    android_sub = android.add_subparsers(dest="action", required=True, metavar="ACTION")
    setup = android_sub.add_parser(
        "setup", help="set up this machine and Waydroid (downloads ~914 MB once; needs root)"
    )
    setup.set_defaults(func=cmd_android_setup)
    remove = android_sub.add_parser(
        "remove", help="undo setup (Google's downloaded files stay; needs root)"
    )
    remove.set_defaults(func=cmd_android_remove)
    download = android_sub.add_parser(
        "download", help="download Google's Android files (PCS and two framework jars, ~914 MB)"
    )
    download.set_defaults(func=cmd_android_download)
    status = android_sub.add_parser(
        "status",
        help="show Android's session, PCS and accounts (starts Android if it isn't running)",
    )
    status.add_argument(
        "--wait",
        type=float,
        metavar="SECONDS",
        help="wait up to this long for PCS to connect and report a device id",
    )
    status.set_defaults(func=cmd_android_status)
    launch = android_sub.add_parser("launch", help="start an installed game in its own window")
    launch.add_argument("package")
    launch.add_argument(
        "--resolution",
        type=_size,
        metavar="WxH",
        help="the size the game renders at in fullscreen, scaled to its window "
        "(default: the monitor's native resolution)",
    )
    launch.add_argument(
        "--window",
        choices=("fullscreen", "windowed"),
        help="open the game fullscreen or in a window, and remember it for its next launches "
        "(default: as last chosen, else windowed)",
    )
    launch.set_defaults(func=cmd_android_launch)
    stop = android_sub.add_parser("stop", help="close a game and all its processes")
    stop.add_argument("package")
    stop.set_defaults(func=cmd_android_stop)
    idle = android_sub.add_parser(
        "idle-stop", help="show or set how long Android may go unused before it stops"
    )
    idle.add_argument("minutes", nargs="?", type=float, metavar="MINUTES", help="0: never stop it")
    idle.set_defaults(func=cmd_android_idle_stop)

    return parser


def _warn(parent: QWidget, message: str) -> None:
    """A warning over the window, which stays usable."""
    box = QMessageBox(
        QMessageBox.Icon.Warning, "Recess", message, QMessageBox.StandardButton.Ok, parent
    )
    box.setAttribute(Qt.WidgetAttribute.WA_DeleteOnClose)
    box.setModal(False)
    box.show()


def _fail(args: argparse.Namespace, message: str) -> int:
    print(message, file=sys.stderr)
    if getattr(args, "launcher", False):
        _app = QApplication.instance() or QApplication(sys.argv[:1])  # keeps it alive
        QApplication.setDesktopFileName(DESKTOP_ID)
        QMessageBox.critical(None, "Recess", message)
    return 1


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    logging.basicConfig(level=log_level(args.verbose), format="%(levelname)s %(name)s: %(message)s")
    try:
        return args.func(args)
    except KeyboardInterrupt:
        print(file=sys.stderr)
        return 130
    except SignInRequired as e:
        return _fail(args, f"{e}\nRun `recess login` again.")
    except (
        LoginError,
        RequestError,
        google_files.GoogleFilesError,
        overlay.OverlayError,
        DaemonError,
        Disconnected,
        AgentError,
        WaydroidError,
        ValueError,
        OSError,
    ) as e:
        return _fail(args, f"error: {e}")
    except subprocess.CalledProcessError as e:
        return _fail(args, f"error: `{' '.join(e.cmd)}` failed: {(e.stderr or '').strip()}")


if __name__ == "__main__":
    sys.exit(main())
