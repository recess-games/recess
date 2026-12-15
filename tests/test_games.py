"""Launching and stopping a game. PCS and our service in Android are faked; time is a fake
clock the fake sleep moves."""

from types import SimpleNamespace

import pytest

import recess.__main__ as cli
from recess.android.agent import AgentError
from recess.android.waydroid import WaydroidError
from recess.core.display import DisplaySettings, Size
from recess.host import games
from recess.host.client import DaemonError
from recess.host.pcs import Disconnected
from recess.host.pcs_host import RequestError
from recess.proto.defs.play.games.battlestar.service.v1.proto import ipc_pb2

PKG = "com.mobile.legends"


# --- the datagrams ---------------------------------------------------------------------------


@pytest.mark.parametrize("preserve", [False, True])
def test_launch_datagram(preserve):
    datagram = games.launch_datagram(PKG, preserve)
    assert datagram.WhichOneof("request_body") == "launch_game_pcs_request"
    launch = datagram.launch_game_pcs_request
    assert launch.package_name == PKG
    assert launch.preserve_if_already_running is preserve
    assert launch.HasField("user_id") and launch.user_id.id == 0  # user 0: empty, but set
    assert launch.user_mouse_speed == games.MOUSE_SPEED


def test_launch_carries_nothing_else():
    """Without a display, no display_settings."""
    launch = games.launch_datagram(PKG, True).launch_game_pcs_request
    names = {f.name for f, _ in launch.ListFields()}
    assert names == {"package_name", "preserve_if_already_running", "user_id", "user_mouse_speed"}


def test_a_first_launch_doesnt_say_preserve():
    launch = games.launch_datagram(PKG).launch_game_pcs_request
    assert "preserve_if_already_running" not in {f.name for f, _ in launch.ListFields()}


def test_exit_datagram():
    datagram = games.exit_datagram(PKG)
    assert datagram.WhichOneof("request_body") == "exit_game_request"
    assert datagram.exit_game_request.package_name == PKG
    assert {f.name for f, _ in datagram.exit_game_request.ListFields()} == {"package_name"}


# --- fakes -----------------------------------------------------------------------------------


class Clock:
    def __init__(self, monkeypatch):
        self.now = 1000.0
        self.sleeps: list[float] = []
        monkeypatch.setattr(games.time, "monotonic", lambda: self.now)

    def sleep(self, seconds):
        self.sleeps.append(seconds)
        self.now += seconds


class FakeAgent:
    """Android, as far as games.py sees it. `alive_after`: the game's processes appear once
    they've been asked about this many times (None: never)."""

    def __init__(self, alive=False):
        self.alive = alive
        self.prepared: list[tuple[str, bool]] = []
        self.stopped: list[str] = []
        self.alive_after: int | None = None
        self.looks = 0
        self.dies_on_exit = False
        self.dies_on_stop = True

    def prepare_launch(self, package, windowed):
        self.prepared.append((package, windowed))

    def running(self, package):
        assert package == PKG
        self.looks += 1
        if self.alive_after is not None and self.looks >= self.alive_after:
            self.alive = True
        return self.alive

    def stop(self, package):
        self.stopped.append(package)
        if self.dies_on_stop:
            self.alive = False


class FakeClient:
    def __init__(self, agent: FakeAgent, error=None):
        self.agent = agent
        self.error = error
        self.sent: list[tuple[ipc_pb2.Datagram, float]] = []
        self.opened = 0
        self.closed = 0

    def __call__(self):  # the connect factory
        self.opened += 1
        return self

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.closed += 1

    user: ipc_pb2.AndroidUserState | None = None  # PCS's state, with its app list

    def status(self):
        return SimpleNamespace(user=self.user)

    def request(self, datagram, timeout):
        self.sent.append((datagram, timeout))
        if datagram.WhichOneof("request_body") == "exit_game_request" and self.agent.dies_on_exit:
            self.agent.alive = False
        if self.error:
            raise self.error
        return []

    def kinds(self):
        return [d.WhichOneof("request_body") for d, _ in self.sent]


@pytest.fixture
def clock(monkeypatch):
    return Clock(monkeypatch)


@pytest.fixture(autouse=True)
def data_home(monkeypatch, tmp_path):
    """Saved window modes go to a scratch state.json, never the user's."""
    monkeypatch.setenv("XDG_DATA_HOME", str(tmp_path / "data"))


def launch(agent, conn, clock):
    return games.launch(PKG, conn, lambda: agent, clock.sleep)  # type: ignore[arg-type]


def stop(agent, conn, clock):
    return games.stop(PKG, conn, lambda: agent, clock.sleep)  # type: ignore[arg-type]


# --- launching -------------------------------------------------------------------------------


def test_a_launch_prepares_android_for_the_game(clock):
    agent = FakeAgent()
    agent.alive_after = 1
    conn = FakeClient(agent)
    assert launch(agent, conn, clock) is True
    assert agent.prepared == [(PKG, True)]  # windowed by default


def test_a_game_that_starts_is_asked_for_once(clock):
    agent = FakeAgent()
    agent.alive_after = 3  # a couple of seconds after PCS's reply
    conn = FakeClient(agent)
    assert launch(agent, conn, clock) is True
    ((sent, timeout),) = conn.sent
    assert sent == games.launch_datagram(PKG, False)
    assert timeout == games.REQUEST_TIMEOUT
    assert conn.opened == conn.closed == 1


def test_a_game_that_doesnt_show_up_is_asked_for_again_with_preserve(clock):
    agent = FakeAgent()
    # Never there during the first check (LAUNCH_CHECK s at 1 s a poll), there just after.
    agent.alive_after = games.LAUNCH_CHECK + 2
    conn = FakeClient(agent)
    assert launch(agent, conn, clock) is True
    assert [d for d, _ in conn.sent] == [
        games.launch_datagram(PKG, False),
        games.launch_datagram(PKG, True),
    ]


def test_a_game_that_never_starts_is_a_failure_after_two_tries(clock):
    agent = FakeAgent()
    conn = FakeClient(agent)
    assert launch(agent, conn, clock) is False
    assert conn.kinds() == ["launch_game_pcs_request"] * 2
    # Each try waits its full check, polling every second.
    assert sum(clock.sleeps) == 2 * games.LAUNCH_CHECK
    assert set(clock.sleeps) == {1}


def test_an_already_running_game_launches_at_once(clock):
    agent = FakeAgent(alive=True)
    conn = FakeClient(agent)
    assert launch(agent, conn, clock) is True
    assert clock.sleeps == []


@pytest.mark.parametrize("error", [TimeoutError("no reply"), RequestError("refused")])
def test_a_reply_that_doesnt_come_or_fails_leaves_it_to_the_process_check(clock, error):
    agent = FakeAgent()
    agent.alive_after = 2
    conn = FakeClient(agent, error)
    assert launch(agent, conn, clock) is True
    assert len(conn.sent) == 1


@pytest.mark.parametrize("error", [Disconnected("PCS isn't connected"), DaemonError("gone")])
def test_pcs_or_the_daemon_unreachable_is_raised(clock, error):
    agent = FakeAgent()
    with pytest.raises(type(error)):
        launch(agent, FakeClient(agent, error), clock)


def test_no_android_is_raised_before_anything_is_sent(clock):
    conn = FakeClient(FakeAgent())

    def no_android():
        raise WaydroidError("Android isn't running")

    with pytest.raises(WaydroidError):
        games.launch(PKG, conn, no_android, clock.sleep)  # type: ignore[arg-type]
    assert conn.sent == []


# --- stopping --------------------------------------------------------------------------------


def test_a_game_that_exits_isnt_force_stopped(clock):
    agent = FakeAgent(alive=True)
    agent.dies_on_exit = True
    conn = FakeClient(agent)
    assert stop(agent, conn, clock) is True
    assert [d for d, _ in conn.sent] == [games.exit_datagram(PKG)]
    assert agent.stopped == []


def test_a_game_left_running_is_force_stopped(clock):
    """What PCS on Waydroid does: ExitGameRequest alone leaves the game up."""
    agent = FakeAgent(alive=True)
    conn = FakeClient(agent)
    assert stop(agent, conn, clock) is True
    assert agent.stopped == [PKG]
    assert sum(clock.sleeps) == games.EXIT_GRACE  # the grace first


def test_a_game_that_wont_die_is_a_failure(clock):
    agent = FakeAgent(alive=True)
    agent.dies_on_stop = False
    assert stop(agent, FakeClient(agent), clock) is False
    assert agent.stopped == [PKG]


def test_stopping_a_game_that_isnt_running_is_quick(clock):
    agent = FakeAgent(alive=False)
    conn = FakeClient(agent)
    assert stop(agent, conn, clock) is True
    assert conn.kinds() == ["exit_game_request"]
    assert clock.sleeps == []


def test_an_exit_without_a_reply_still_force_stops(clock):
    agent = FakeAgent(alive=True)
    assert stop(agent, FakeClient(agent, TimeoutError("no reply")), clock) is True
    assert agent.stopped == [PKG]


# --- the CLI ---------------------------------------------------------------------------------


@pytest.fixture
def monitor(monkeypatch):
    """The CLI's monitor: 3440x1440."""
    from recess.store import screens

    size: list[Size | None] = [Size(3440, 1440)]
    monkeypatch.setattr(screens, "monitor_size", lambda: size[0])
    return size


@pytest.mark.parametrize("command, name", [("launch", "launch"), ("stop", "stop")])
@pytest.mark.parametrize("result, code", [(True, 0), (False, 1)])
def test_cli_exit_codes(monkeypatch, monitor, command, name, result, code):
    called = []
    monkeypatch.setattr(
        games, name, lambda package, display=None, window=None: called.append(package) or result
    )
    assert cli.main(["android", command, PKG]) == code
    assert called == [PKG]


@pytest.mark.parametrize("command", ["launch", "stop"])
@pytest.mark.parametrize(
    "error",
    [
        DaemonError("the PCS daemon isn't running"),
        Disconnected("PCS isn't connected"),
        AgentError("can't reach Android"),
        WaydroidError("Android isn't running"),
    ],
)
def test_cli_errors_are_reported(monkeypatch, capsys, monitor, command, error):
    def fail(package, display=None, window=None):
        raise error

    monkeypatch.setattr(games, command, fail)
    assert cli.main(["android", command, PKG]) == 1
    assert f"error: {error}" in capsys.readouterr().err


# --- the resolution --------------------------------------------------------------------------

DISPLAY = DisplaySettings(Size(2520, 1080), (Size(1680, 720), Size(2520, 1080), Size(3360, 1440)))


def test_a_launch_without_a_resolution_leaves_androids_display_alone():
    assert not games.launch_datagram(PKG).launch_game_pcs_request.HasField("display_settings")


def test_a_launch_carries_the_resolution_and_the_sizes_on_offer():
    settings = games.launch_datagram(PKG, display=DISPLAY).launch_game_pcs_request.display_settings
    assert (settings.display_size.width, settings.display_size.height) == (2520, 1080)
    assert [(s.width, s.height) for s in settings.available_display_sizes] == [
        (1680, 720),
        (2520, 1080),
        (3360, 1440),
    ]


def test_a_launch_leaves_density_and_frame_rate_to_android():
    """PCS keeps the density when none is given ("No display density specified")."""
    settings = games.launch_datagram(PKG, display=DISPLAY).launch_game_pcs_request.display_settings
    assert settings.display_density == 0
    assert settings.fps_cap == 0 and not settings.available_fps_caps
    assert settings.vsync_period_ns == 0 and not settings.sharpening_enabled


def test_both_tries_ask_for_the_resolution(clock):
    agent = FakeAgent()
    agent.alive_after = games.LAUNCH_CHECK + 2
    conn = FakeClient(agent)
    launched = games.launch(
        PKG,
        conn,
        lambda: agent,
        clock.sleep,
        display=DISPLAY,
        window="fullscreen",  # type: ignore[arg-type]
    )
    assert launched is True
    assert [d for d, _ in conn.sent] == [
        games.launch_datagram(PKG, False, DISPLAY),
        games.launch_datagram(PKG, True, DISPLAY),
    ]


def cli_launch(monkeypatch, *args: str) -> tuple[int, list]:
    asked = []
    monkeypatch.setattr(
        games, "launch", lambda package, display=None, window=None: asked.append(display) or True
    )
    return cli.main(["android", "launch", PKG, *args]), asked


def test_the_cli_launches_at_the_monitors_native_resolution(monkeypatch, monitor):
    code, asked = cli_launch(monkeypatch)
    assert code == 0
    assert asked == [DisplaySettings(Size(3440, 1440), (Size(3440, 1440),))]


def test_the_cli_takes_any_resolution(monkeypatch, monitor):
    code, asked = cli_launch(monkeypatch, "--resolution", "1920x1080")
    assert code == 0
    assert asked == [DisplaySettings(Size(1920, 1080), (Size(1920, 1080),))]


def test_the_cli_refuses_a_malformed_resolution(monkeypatch, capsys, monitor):
    with pytest.raises(SystemExit):
        cli_launch(monkeypatch, "--resolution", "big")
    assert "not a size like 1920x1080: big" in capsys.readouterr().err


def test_without_a_monitor_the_cli_launches_at_androids_size(monkeypatch, monitor):
    monitor[0] = None
    code, asked = cli_launch(monkeypatch)
    assert (code, asked) == (0, [None])


def test_without_a_monitor_a_resolution_still_applies(monkeypatch, monitor):
    monitor[0] = None
    code, asked = cli_launch(monkeypatch, "--resolution", "1280x720")
    assert code == 0
    assert asked[0].size == Size(1280, 720)


# --- window modes: windowed unless the game's saved mode is fullscreen -----------------------


def user_with(package: str, orientation: int) -> ipc_pb2.AndroidUserState:
    user = ipc_pb2.AndroidUserState()
    user.apps.installed_apps.add(package_name=package, default_screen_orientation=orientation)
    return user


@pytest.mark.parametrize(
    ("orientation", "portrait"),
    [
        (ipc_pb2.App.PORTRAIT, True),  # Dragon Ball Legends
        (ipc_pb2.App.USER_PORTRAIT, True),  # Ludo King
        (ipc_pb2.App.SENSOR_PORTRAIT, True),
        (ipc_pb2.App.REVERSE_PORTRAIT, True),
        (ipc_pb2.App.SENSOR_LANDSCAPE, False),  # Mobile Legends
        (ipc_pb2.App.LANDSCAPE, False),
        (ipc_pb2.App.UNSPECIFIED, False),
        (ipc_pb2.App.FULL_SENSOR, False),
    ],
)
def test_portrait_is_the_main_activitys_orientation(orientation, portrait):
    assert games.is_portrait(user_with(PKG, orientation), PKG) is portrait


def test_an_unknown_game_is_landscape():
    assert games.is_portrait(None, PKG) is False  # PCS hasn't reported yet
    assert games.is_portrait(user_with("other.game", ipc_pb2.App.PORTRAIT), PKG) is False


def launch_with(clock, tmp_path, window=None, orientation=None):
    agent = FakeAgent()
    agent.alive_after = 1
    conn = FakeClient(agent)
    if orientation is not None:
        conn.user = user_with(PKG, orientation)
    launched = games.launch(
        PKG,
        conn,  # type: ignore[arg-type]
        lambda: agent,  # type: ignore[arg-type,return-value]
        clock.sleep,
        display=DISPLAY,
        window=window,
        state_path=tmp_path / "state.json",
    )
    assert launched is True
    return agent, conn


def test_a_game_opens_windowed_by_default_at_the_windows_size(clock, tmp_path):
    agent, conn = launch_with(clock, tmp_path)
    assert agent.prepared == [(PKG, True)]
    assert [d for d, _ in conn.sent] == [games.launch_datagram(PKG, False, None)]


def test_a_fullscreen_game_runs_at_its_resolution(clock, tmp_path):
    agent, conn = launch_with(clock, tmp_path, "fullscreen", ipc_pb2.App.SENSOR_LANDSCAPE)
    assert agent.prepared == [(PKG, False)]
    assert [d for d, _ in conn.sent] == [games.launch_datagram(PKG, False, DISPLAY)]


def test_a_fullscreen_portrait_game_runs_at_9_16(clock, tmp_path):
    """DISPLAY is 2520x1080: 9:16 at 1080 lines is 607, rounded down to 600."""
    _, conn = launch_with(clock, tmp_path, "fullscreen", ipc_pb2.App.PORTRAIT)
    ((sent, _),) = conn.sent
    size = sent.launch_game_pcs_request.display_settings.display_size
    assert (size.width, size.height) == (600, 1080)


def test_the_chosen_mode_is_remembered(clock, tmp_path):
    launch_with(clock, tmp_path, "fullscreen")
    agent, _ = launch_with(clock, tmp_path)  # no choice: the saved one
    assert agent.prepared == [(PKG, False)]
    launch_with(clock, tmp_path, "windowed")
    agent, _ = launch_with(clock, tmp_path)
    assert agent.prepared == [(PKG, True)]


def test_android_is_prepared_before_the_launch_request(clock, tmp_path):
    """The composer reads it when the game's window is created."""
    agent = FakeAgent()
    agent.alive_after = 1
    conn = FakeClient(agent)
    seen = []
    request = conn.request
    conn.request = lambda d, t: seen.append(list(agent.prepared)) or request(d, t)  # type: ignore[method-assign]
    games.launch(PKG, conn, lambda: agent, clock.sleep, state_path=tmp_path / "s.json")  # type: ignore[arg-type]
    assert seen[0] == [(PKG, True)]


def test_the_cli_passes_a_chosen_mode_on(monkeypatch, monitor):
    asked = []
    monkeypatch.setattr(
        games, "launch", lambda package, display=None, window=None: asked.append(window) or True
    )
    assert cli.main(["android", "launch", PKG, "--window", "fullscreen"]) == 0
    assert cli.main(["android", "launch", PKG]) == 0
    assert asked == ["fullscreen", None]  # None: launch uses the saved mode
