"""The page's library: lifecycle states mapped from PCS's install sessions, the installed
games and the page's requests."""

import json

import pytest

from recess.host.pcs_host import AndroidState, InstalledApp, Session
from recess.proto.defs.play.games.battlestar.client.v1.proto.local_state_pb2 import (
    Lifecycle,
    LocalGame,
)
from recess.proto.defs.play.games.battlestar.service.v1.proto import ipc_pb2
from recess.store import library
from recess.store.library import Library, load_cache, local_game, save_cache

PKG = "com.ludo.king"
START = 1_800_000_000_000  # when the store started
LUDO = InstalledApp(PKG, 425, 1_700_000_000_000)


def session(
    status="pending", package=PKG, started=START + 1, **kw
) -> ipc_pb2.AndroidInstallSession:
    s = ipc_pb2.AndroidInstallSession(package_name=package, started_timestamp_ms=started)
    if status == "downloading":
        s.downloading.progress_percentage = kw.get("percent", 40)
        s.downloading.finished_bytes = kw.get("done", 400)
        s.downloading.total_bytes = kw.get("total", 1000)
        s.download_size_bytes = kw.get("size", 0)
    elif status == "finished":
        s.finished.result = kw.get("result", 3)
        s.finished.timestamp_ms = kw.get("at", START + 10)
    else:
        getattr(s, status).SetInParent()
    return s


def state(*sessions, apps=None) -> AndroidState:
    user = ipc_pb2.AndroidUserState()
    user.android_install_sessions.install_sessions.extend(sessions)
    return AndroidState(True, user, None, Session.RUNNING, apps=apps)


def lib(*sessions, installed=(), apps=None) -> Library:
    lib = Library(since_ms=START, installed=tuple(installed))
    lib.follow(state(*sessions, apps=apps))
    return lib


def states(lib: Library, now_ms: int | None = None) -> dict[str, str]:
    return {
        g.game_id.android_package_name: Lifecycle.LifecycleState.Name(g.lifecycle.state)
        for g in lib.games(now_ms)
    }


# --- the mapping table -----------------------------------------------------------------------


@pytest.mark.parametrize(
    "status, first, update",
    [
        ("pending", "PENDING", "UPDATE_PENDING"),
        ("downloading", "DOWNLOADING", "UPDATE_DOWNLOADING"),
        ("installing", "INSTALLING", "UPDATE_INSTALLING"),
        ("canceling", "STOPPING", "STOPPING"),
    ],
)
def test_sessions_map_to_states(status, first, update):
    assert states(lib(session(status))) == {PKG: first}
    assert states(lib(session(status), installed=[LUDO])) == {PKG: update}


def test_installed_games_are_installed_with_version_and_time():
    (game,) = lib(installed=[LUDO]).games()
    assert game.lifecycle.state == Lifecycle.INSTALLED
    assert game.platform == LocalGame.PLATFORM_ANDROID
    assert game.installed_version_info.version_code == 425
    assert game.installed_timestamp_ms == LUDO.installed_ms


def test_a_download_carries_percentage_and_bytes():
    (game,) = lib(session("downloading", percent=40, done=400, total=1000)).games()
    assert game.lifecycle.download_progress_percentage == 40
    assert game.lifecycle.download_progress.bytes_downloaded == 400
    assert game.lifecycle.download_progress.bytes_total == 1000


def test_without_a_total_the_sessions_size_is_used():
    (game,) = lib(session("downloading", total=0, size=5000)).games()
    assert game.lifecycle.download_progress.bytes_total == 5000


def test_an_update_download_carries_the_percentage_only():
    (game,) = lib(session("downloading"), installed=[LUDO]).games()
    assert game.lifecycle.download_progress_percentage == 40
    assert not game.lifecycle.HasField("download_progress")
    assert game.installed_version_info.version_code == 425


def test_a_failure_after_the_store_started_shows():
    assert states(lib(session("finished", result=1))) == {PKG: "INSTALL_FAILURE"}


def test_a_failure_from_before_the_store_started_doesnt():
    assert states(lib(session("finished", result=1, at=START - 1))) == {}


def test_a_cancel_drops_the_entry():
    assert states(lib(session("finished", result=library.CANCELED))) == {}


def test_a_canceled_update_leaves_it_installed():
    assert states(lib(session("finished", result=library.CANCELED), installed=[LUDO])) == {
        PKG: "INSTALLED"
    }


def test_completed_but_not_listed_yet_is_still_installing():
    assert states(lib(session("finished", result=3))) == {PKG: "INSTALLING"}


def test_completed_and_listed_is_installed():
    assert states(lib(session("finished", result=3), installed=[LUDO])) == {PKG: "INSTALLED"}


def test_the_newest_session_of_a_package_counts():
    old = session("finished", result=1, started=START + 1)
    new = session("downloading", started=START + 5)
    assert states(lib(old, new)) == {PKG: "DOWNLOADING"}
    assert states(lib(new, old)) == {PKG: "DOWNLOADING"}


def test_games_are_in_package_order():
    l = lib(session(package="z.game"), installed=[InstalledApp("a.game", 1)])
    assert [g.game_id.android_package_name for g in l.games()] == ["a.game", "z.game"]


# --- the page's requests ---------------------------------------------------------------------


def test_a_request_is_pending_until_pcs_picks_it_up():
    l = lib()
    l.request(PKG, START + 100)
    assert states(l) == {PKG: "PENDING"}
    l.follow(state(session("downloading", started=START + 200)))
    assert states(l) == {PKG: "DOWNLOADING"}
    assert l.requested == {}


def test_an_old_failure_doesnt_hide_a_new_request():
    l = lib(session("finished", result=1, at=START + 10))
    assert states(l) == {PKG: "INSTALL_FAILURE"}
    l.request(PKG, START + 100)  # tried again
    assert states(l) == {PKG: "PENDING"}
    l.follow(state(session("finished", result=1, at=START + 200)))  # failed again
    assert states(l) == {PKG: "INSTALL_FAILURE"}


def test_a_request_for_an_installed_game_is_an_update():
    l = lib(installed=[LUDO])
    l.request(PKG, START + 100)
    assert states(l) == {PKG: "UPDATE_PENDING"}


def test_a_request_that_couldnt_be_sent_fails():
    l = lib()
    l.request(PKG, START + 100)
    l.fail(PKG, START + 101)
    assert states(l) == {PKG: "INSTALL_FAILURE"}
    l.request(PKG, START + 200)  # retried
    assert states(l) == {PKG: "PENDING"}


def test_a_failure_without_a_request_changes_nothing():
    l = lib()
    l.fail(PKG, START + 1)
    assert states(l) == {}


def test_a_withdrawn_request_is_gone():
    l = lib()
    l.request(PKG, START + 100)
    l.withdraw(PKG)
    assert states(l) == {}


# --- following the daemon --------------------------------------------------------------------


def test_installed_games_follow_the_daemons_reading():
    l = Library(since_ms=START, installed=(LUDO,))
    l.follow(state(apps=()))
    assert states(l) == {}


def test_before_the_daemon_has_read_them_the_cache_stands():
    l = Library(since_ms=START, installed=(LUDO,))
    l.follow(AndroidState(False, None, None))  # no daemon, or not read yet
    assert states(l) == {PKG: "INSTALLED"}


def test_without_pcs_there_are_no_sessions():
    l = lib(session("downloading"))
    l.follow(AndroidState(False, None, None))
    assert states(l) == {}


def test_local_game_without_install_info():
    game = local_game(PKG, Lifecycle.PENDING)
    assert not game.HasField("installed_version_info")
    assert game.installed_timestamp_ms == 0


# --- the cache -------------------------------------------------------------------------------


def test_the_cache_round_trips(tmp_path):
    path = tmp_path / "apps.json"
    apps = (LUDO, InstalledApp("a.game", 7))
    save_cache(apps, path)
    assert load_cache(path) == apps


def test_no_cache_is_no_games(tmp_path):
    assert load_cache(tmp_path / "missing.json") == ()


@pytest.mark.parametrize(
    "content", ["not json", "[]", '{"apps": 5}', '{"apps": [{"package": "a"}]}']
)
def test_a_bad_cache_is_ignored(tmp_path, content):
    path = tmp_path / "apps.json"
    path.write_text(content)
    assert load_cache(path) == ()


def test_the_cache_lives_in_the_data_dir(monkeypatch, tmp_path):
    monkeypatch.setenv("XDG_DATA_HOME", str(tmp_path))
    save_cache((LUDO,))
    assert (
        json.loads((tmp_path / "recess/android-apps.json").read_text())["apps"][0]["package"] == PKG
    )


# --- launching and running -------------------------------------------------------------------


def running(*packages, apps=(LUDO,)) -> AndroidState:
    return AndroidState(True, None, None, Session.RUNNING, apps=apps, running=packages)


def test_play_is_launching():
    l = Library(since_ms=START, installed=(LUDO,))
    l.launch(PKG, START + 100)
    assert states(l, START + 200) == {PKG: "LAUNCHING"}


def test_a_running_game_is_running():
    l = Library(since_ms=START)
    l.follow(running(PKG))
    assert states(l) == {PKG: "RUNNING"}


def test_launching_turns_running_once_it_has_a_process():
    l = Library(since_ms=START, installed=(LUDO,))
    l.launch(PKG, START + 100)
    l.follow(running(PKG))
    assert states(l, START + 200) == {PKG: "RUNNING"}
    assert l.launching == {}  # done with
    l.follow(running())  # closed
    assert states(l, START + 300) == {PKG: "INSTALLED"}


def test_a_launch_that_ended_without_a_process_is_installed():
    l = Library(since_ms=START, installed=(LUDO,))
    l.launch(PKG, START + 100)
    l.launch_ended(PKG)
    assert states(l, START + 200) == {PKG: "INSTALLED"}


def test_a_launch_that_never_shows_a_process_times_out():
    l = Library(since_ms=START, installed=(LUDO,))
    l.launch(PKG, START)
    assert states(l, START + library.LAUNCH_TIMEOUT_MS) == {PKG: "LAUNCHING"}
    assert states(l, START + library.LAUNCH_TIMEOUT_MS + 1) == {PKG: "INSTALLED"}
    assert l.launching == {}


def test_without_a_time_a_launch_doesnt_time_out():
    l = Library(since_ms=START, installed=(LUDO,))
    l.launch(PKG, START)
    assert states(l) == {PKG: "LAUNCHING"}


def test_a_running_list_not_read_yet_keeps_the_last():
    l = Library(since_ms=START)
    l.follow(running(PKG))
    l.follow(AndroidState(True, None, None, Session.RUNNING, apps=(LUDO,)))  # running None
    assert states(l) == {PKG: "RUNNING"}


def test_a_running_game_thats_not_installed_isnt_listed():
    l = Library(since_ms=START)
    l.follow(running("com.other.game"))
    assert states(l) == {PKG: "INSTALLED"}


def test_an_update_shows_over_running():
    l = Library(since_ms=START)
    l.follow(running(PKG))
    user = ipc_pb2.AndroidUserState()
    user.android_install_sessions.install_sessions.append(session("downloading"))
    l.follow(AndroidState(True, user, None, Session.RUNNING, apps=(LUDO,), running=(PKG,)))
    assert states(l) == {PKG: "UPDATE_DOWNLOADING"}


def test_is_launching_until_the_timeout():
    l = Library(since_ms=START, installed=(LUDO,))
    assert not l.is_launching(PKG, START)
    l.launch(PKG, START)
    assert l.is_launching(PKG, START + library.LAUNCH_TIMEOUT_MS)
    assert not l.is_launching(PKG, START + library.LAUNCH_TIMEOUT_MS + 1)
    assert l.launching == {}


# --- uninstalls ------------------------------------------------------------------------------


def uninstall_state(result, at=START + 50, apps=(LUDO,)) -> AndroidState:
    s = state(apps=apps)
    assert s.user is not None
    session = s.user.android_uninstall_sessions.uninstall_sessions.add(package_name=PKG)
    session.finished.result = result
    session.finished.timestamp_ms = at
    return s


def test_uninstalling_until_android_no_longer_lists_it():
    l = lib(apps=(LUDO,))
    l.uninstall(PKG, START + 20)
    assert states(l) == {PKG: "UNINSTALLING"}
    l.follow(state(apps=(LUDO,)))
    assert states(l) == {PKG: "UNINSTALLING"}
    l.follow(state(apps=()))
    assert states(l) == {}
    assert l.uninstalling == {}


def test_a_running_game_being_uninstalled_says_so():
    l = lib(apps=(LUDO,))
    l.running = (PKG,)
    l.uninstall(PKG, START)
    assert states(l) == {PKG: "UNINSTALLING"}


def test_a_game_installed_and_uninstalled_stays_gone():
    """PCS still lists the install as finished: it isn't a new one."""
    done = session("finished", at=START + 10)
    l = lib(done, apps=(LUDO,))
    l.uninstall(PKG, START + 20)
    l.follow(state(done, apps=()))
    assert states(l) == {}


def test_it_can_be_installed_again():
    done = session("finished", at=START + 10)
    l = lib(done, apps=(LUDO,))
    l.follow(state(done, apps=()))
    l.request(PKG, START + 30)
    assert states(l) == {PKG: "PENDING"}
    l.follow(state(session("finished", at=START + 40), apps=()))
    assert states(l) == {PKG: "INSTALLING"}  # done, and not listed yet


@pytest.mark.parametrize("result", [2, 3, 4])
def test_a_failed_uninstall_leaves_it_installed(result):
    l = lib(apps=(LUDO,))
    l.uninstall(PKG, START + 20)
    l.follow(uninstall_state(result))
    assert states(l) == {PKG: "INSTALLED"}


def test_a_failure_from_before_doesnt_end_this_uninstall():
    l = lib(apps=(LUDO,))
    l.uninstall(PKG, START + 60)
    l.follow(uninstall_state(2, at=START + 50))
    assert states(l) == {PKG: "UNINSTALLING"}


def test_a_failed_update_doesnt_show_after_an_uninstall():
    l = lib(apps=(LUDO,))
    l.request(PKG, START)
    l.fail(PKG, START + 1)
    assert states(l) == {PKG: "INSTALLED"}
    l.follow(state(apps=()))
    assert states(l) == {}


def test_only_the_request_that_was_meant_ends():
    l = lib(apps=(LUDO,))
    l.request(PKG, START + 2)
    assert not l.request_ended(PKG, START + 1)
    assert states(l) == {PKG: "UPDATE_PENDING"}
    assert l.request_ended(PKG, START + 2)
    assert states(l) == {PKG: "INSTALLED"}
    l.uninstall(PKG, START + 3)
    assert not l.uninstall_ended(PKG, START + 2)
    assert l.uninstall_ended(PKG)
    assert not l.uninstall_ended(PKG)
