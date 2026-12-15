"""Handing installs, cancels and launches to PCS."""

import pytest
from PySide6.QtCore import QCoreApplication

from recess.android.agent import AgentError
from recess.android.waydroid import WaydroidError
from recess.host import games
from recess.host.client import DaemonError
from recess.host.pcs import Disconnected
from recess.host.pcs_host import UnknownMessage
from recess.proto.defs.play.games.battlestar.client.v1.proto import desktop_pb2
from recess.proto.defs.play.games.battlestar.service.v1.proto import ipc_pb2
from recess.store.installer import (
    Installer,
    cancel_datagram,
    install_datagram,
    is_android,
    uninstall_datagram,
    update_datagram,
)

EMAIL = "player@example.com"


def page_install(**kw) -> desktop_pb2.InstallGameRequest:
    fields = {
        "package_name": "com.ludo.king",
        "attempt_free_purchase": True,
        "acquisition_token": "acq-token",
        "platform": desktop_pb2.PLATFORM_ANDROID,
        "game_install_referrer": "utm_source=store",
        "download_url": "https://not-for-android.example",
    }
    fields.update(kw)
    return desktop_pb2.InstallGameRequest(**fields)


@pytest.mark.parametrize(
    "fields, android",
    [
        ({"platform": desktop_pb2.PLATFORM_ANDROID}, True),
        ({"platform": desktop_pb2.PLATFORM_UNKNOWN, "package_type": 1}, True),
        ({"platform": desktop_pb2.PLATFORM_PC, "package_type": 3}, False),
        ({"platform": desktop_pb2.PLATFORM_UNKNOWN}, False),
    ],
)
def test_is_android(fields, android):
    assert is_android(desktop_pb2.InstallGameRequest(package_name="a", **fields)) is android


def test_install_carries_the_pages_token_flag_and_referrer():
    datagram = install_datagram(page_install(), EMAIL)
    assert datagram.WhichOneof("request_body") == "install_game_request"
    install = datagram.install_game_request
    assert install.package_name == "com.ludo.king"
    assert install.account_email == EMAIL
    assert install.acquisition_token == "acq-token"
    assert install.attempt_free_purchase is True
    assert install.game_install_referrer == "utm_source=store"
    assert install.HasField("user_id") and install.user_id.id == 0  # user 0: empty, but set


def test_install_carries_nothing_else():
    install = install_datagram(page_install(), EMAIL).install_game_request
    expected = {
        "package_name",
        "account_email",
        "acquisition_token",
        "attempt_free_purchase",
        "game_install_referrer",
        "user_id",
    }
    assert {f.name for f, _ in install.ListFields()} == expected


def test_an_owned_game_installs_without_a_token():
    request = page_install(
        acquisition_token="", attempt_free_purchase=False, game_install_referrer=""
    )
    install = install_datagram(request, EMAIL).install_game_request
    assert {f.name for f, _ in install.ListFields()} == {"package_name", "account_email", "user_id"}


def test_cancel():
    cancel = cancel_datagram("com.ludo.king").cancel_install_request
    assert cancel.package_name == "com.ludo.king"
    assert cancel.platform == ipc_pb2.PLATFORM_ANDROID
    assert cancel.HasField("user_id")


# --- sending ---------------------------------------------------------------------------------


class FakeClient:
    def __init__(self, error=None):
        self.error = error
        self.sent: list[tuple[ipc_pb2.Datagram, float]] = []
        self.closed = False

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.closed = True

    def request(self, datagram, timeout):
        self.sent.append((datagram, timeout))
        if self.error:
            raise self.error
        return []


def installer(qapp, client=None, connect_error=None):
    failed: list[str] = []
    client = client or FakeClient()

    def connect():
        if connect_error:
            raise connect_error
        return client

    return Installer(failed.append, connect=connect), client, failed


def settle(thread):
    thread.join(5)
    QCoreApplication.processEvents()


def test_install_is_sent(qapp):
    inst, client, failed = installer(qapp)
    settle(inst.install(page_install(), EMAIL))
    ((sent, _),) = client.sent
    assert sent == install_datagram(page_install(), EMAIL)
    assert client.closed
    assert failed == []


@pytest.mark.parametrize(
    "error", [Disconnected("PCS isn't connected"), UnknownMessage("?"), DaemonError("gone")]
)
def test_an_install_that_cant_reach_pcs_fails(qapp, error):
    inst, _, failed = installer(qapp, FakeClient(error))
    settle(inst.install(page_install(), EMAIL))
    assert failed == ["com.ludo.king"]


def test_no_daemon_fails(qapp):
    inst, _, failed = installer(qapp, connect_error=DaemonError("the PCS daemon isn't running"))
    settle(inst.install(page_install(), EMAIL))
    assert failed == ["com.ludo.king"]


def test_a_timeout_isnt_a_failure(qapp):
    """PCS may still be working on it: the sessions tell."""
    inst, _, failed = installer(qapp, FakeClient(TimeoutError("no reply")))
    settle(inst.install(page_install(), EMAIL))
    assert failed == []


def test_cancel_is_sent_and_never_fails_the_game(qapp):
    inst, client, failed = installer(qapp, FakeClient(Disconnected("gone")))
    settle(inst.cancel("com.ludo.king"))
    assert client.sent[0][0] == cancel_datagram("com.ludo.king")
    assert failed == []


# --- launching -------------------------------------------------------------------------------


displays: list = []  # what each launch was asked to run at


def launcher(qapp, monkeypatch, outcome):
    """An Installer whose games.launch gives `outcome` (or raises it)."""
    launched: list[tuple[str, bool]] = []
    calls = []
    displays.clear()

    def launch(package, connect, display=None):
        calls.append((package, connect))
        displays.append(display)
        if isinstance(outcome, BaseException):
            raise outcome
        return outcome

    monkeypatch.setattr(games, "launch", launch)
    connect = lambda: FakeClient()
    inst = Installer(
        lambda p: None, connect=connect, on_launched=lambda p, ok: launched.append((p, ok))
    )
    return inst, connect, calls, launched


@pytest.mark.parametrize("started", [True, False])
def test_a_launch_reports_how_it_went(qapp, monkeypatch, started):
    inst, connect, calls, launched = launcher(qapp, monkeypatch, started)
    settle(inst.launch("com.ludo.king"))
    assert calls == [("com.ludo.king", connect)]  # through the installer's own daemon
    assert launched == [("com.ludo.king", started)]


@pytest.mark.parametrize(
    "error",
    [
        Disconnected("PCS isn't connected"),
        UnknownMessage("?"),
        DaemonError("gone"),
        AgentError("offline"),
        WaydroidError("Android isn't running"),
        OSError("socket"),
    ],
)
def test_a_launch_that_cant_reach_android_didnt_start(qapp, monkeypatch, error):
    inst, _, _, launched = launcher(qapp, monkeypatch, error)
    settle(inst.launch("com.ludo.king"))
    assert launched == [("com.ludo.king", False)]


def test_launches_report_on_the_gui_thread(qapp, monkeypatch):
    import threading

    inst, _, _, _ = launcher(qapp, monkeypatch, True)
    threads = []
    inst._on_launched = lambda p, ok: threads.append(threading.current_thread())
    settle(inst.launch("com.ludo.king"))
    assert threads == [threading.main_thread()]


def test_a_launch_passes_the_resolution_on(qapp, monkeypatch):
    from recess.core.display import DisplaySettings, Size

    display = DisplaySettings(Size(1280, 720), (Size(1280, 720),))
    inst, _, _, _ = launcher(qapp, monkeypatch, True)
    settle(inst.launch("com.ludo.king", display))
    assert displays == [display]


def test_a_launch_without_a_resolution_passes_none(qapp, monkeypatch):
    inst, _, _, _ = launcher(qapp, monkeypatch, True)
    settle(inst.launch("com.ludo.king"))
    assert displays == [None]


# --- updating and uninstalling ---------------------------------------------------------------


def fields_of(message) -> set[str]:
    return {f.name for f, _ in message.ListFields()}


def test_an_update_is_a_plain_install():
    update = update_datagram("com.ludo.king", EMAIL).install_game_request
    assert fields_of(update) == {"package_name", "account_email", "user_id"}
    assert (update.package_name, update.account_email) == ("com.ludo.king", EMAIL)


def test_uninstall():
    uninstall = uninstall_datagram("com.ludo.king").uninstall_game_request
    assert fields_of(uninstall) == {"package_name", "platform", "user_id"}
    assert uninstall.platform == ipc_pb2.PLATFORM_ANDROID


@pytest.mark.parametrize("running", [True, False])
def test_an_update_closes_a_running_game_first(qapp, monkeypatch, running):
    inst, client, failed = installer(qapp)
    stopped = []

    def stop(package, connect):
        assert client.sent == []  # before the update goes out
        stopped.append(package)
        return False  # even a game that won't close is updated

    monkeypatch.setattr(games, "stop", stop)
    settle(inst.update("com.ludo.king", EMAIL, running))
    assert stopped == (["com.ludo.king"] if running else [])
    assert [d for d, _ in client.sent] == [update_datagram("com.ludo.king", EMAIL)]
    assert failed == []


def test_an_update_that_cant_reach_android_fails(qapp, monkeypatch):
    inst, client, failed = installer(qapp)

    def stop(package, connect):
        raise AgentError("can't reach Android")

    monkeypatch.setattr(games, "stop", stop)
    settle(inst.update("com.ludo.king", EMAIL, running=True))
    assert client.sent == []
    assert failed == ["com.ludo.king"]


@pytest.mark.parametrize("error", [None, Disconnected("gone"), TimeoutError("no reply")])
def test_an_uninstall_is_sent_and_reports_its_own_failures(qapp, error):
    client, failed, uninstall_failed = FakeClient(error), [], []
    inst = Installer(
        failed.append, connect=lambda: client, on_uninstall_failed=uninstall_failed.append
    )
    settle(inst.uninstall("com.ludo.king"))
    assert client.sent[0][0] == uninstall_datagram("com.ludo.king")
    assert failed == []  # that would show as a failed install
    assert uninstall_failed == (["com.ludo.king"] if isinstance(error, Disconnected) else [])
