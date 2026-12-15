"""The daemon's Android keeper: bringing the session up (start, thaw,
or use it as it is), listening for PCS once the bridge exists, stopping the daemon when the
session ends, and restarting a PCS that gave up. Waydroid, our service in Android, the host and the clock are
fakes, so each rule is checked exactly."""

import itertools
import re
import threading

import pytest

from recess.android.agent import AgentError
from recess.android.waydroid import Status, WaydroidError
from recess.core.credentials import Credentials
from recess.host import daemon
from recess.host.daemon import Android
from recess.host.pcs_host import AndroidState, Session
from recess.proto.defs.play.games.battlestar.service.v1.proto import ipc_pb2

IP = "192.168.240.112"
EMAIL = "test.user@example.com"
RUNNING = Status("RUNNING", "RUNNING", IP, True)
FROZEN = Status("RUNNING", "FROZEN", IP, True)
STOPPED = Status("STOPPED", "STOPPED", None, True)
UNINITIALIZED = Status("STOPPED", "STOPPED", None, False)


class KeeperHost:
    def __init__(self):
        self.sessions: list[tuple[Session, str | None]] = []
        self.started = 0
        self.start_error: OSError | None = None
        self.connected = False
        self.user = ipc_pb2.AndroidUserState()
        self.running: tuple[str, ...] = ()

    def state(self):
        return AndroidState(
            connected=self.connected,
            user=self.user,
            pcs=None,
            session=Session.RUNNING,
            running=self.running,
        )

    def start(self):
        if self.start_error:
            raise self.start_error
        self.started += 1

    def set_session(self, session, error=None):
        self.sessions.append((session, error))


class FakeAgent:
    def __init__(self, address):
        self.address = address
        self.is_booted = True
        self.restarts = 0
        self.error: AgentError | None = None

    def booted(self):
        return self.is_booted

    def restart_pcs(self):
        if self.error:
            raise self.error
        self.restarts += 1


class Waydroid:
    """What the keeper sees of Waydroid: a status it can change, and what was done to it."""

    def __init__(self, monkeypatch, status: Status):
        self.status = status
        self.started: list = []
        self.thawed = 0
        self.thaw_error: WaydroidError | None = None
        self.wait_error: WaydroidError | None = None
        self.status_error: WaydroidError | None = None
        self.agents: dict[str, FakeAgent] = {}
        monkeypatch.setattr(daemon.waydroid, "status", self._status)
        monkeypatch.setattr(daemon.waydroid, "start_session", self._start)
        monkeypatch.setattr(daemon.waydroid, "thaw", self._thaw)
        monkeypatch.setattr(daemon.waydroid, "wait_running", self._wait)
        monkeypatch.setattr(daemon, "Agent", self._agent)

    def _status(self):
        if self.status_error:
            raise self.status_error
        return self.status

    def _start(self, log_path):
        self.started.append(log_path)
        self.status = RUNNING
        return "starter"

    def _thaw(self):
        self.thawed += 1
        if self.thaw_error:
            raise self.thaw_error
        self.status = RUNNING

    def _wait(self, ready, timeout, starter=None, log_path=None, poll=0.5):
        self.waited_with = starter
        if self.wait_error:
            raise self.wait_error
        return self.status

    def _agent(self, ip):
        return self.agents.setdefault(ip, FakeAgent(ip))

    @property
    def agent(self) -> FakeAgent:
        return self.agents[IP]


class Clock:
    def __init__(self):
        self.now = 1000.0

    def __call__(self):
        return self.now


@pytest.fixture
def host():
    return KeeperHost()


@pytest.fixture
def clock():
    return Clock()


@pytest.fixture
def stops():
    return []


@pytest.fixture
def keeper(host, clock, stops):
    creds = Credentials(email=EMAIL, refresh_token="t")
    return Android(host, stops.append, clock, load_credentials=lambda: creds)


def running_keeper(monkeypatch, host, keeper, status=RUNNING):
    w = Waydroid(monkeypatch, status)
    assert keeper.bring_up()
    host.sessions.clear()
    return w


# --- bringing it up -------------------------------------------------------------------------


def test_a_stopped_session_is_started(monkeypatch, host, keeper):
    w = Waydroid(monkeypatch, STOPPED)
    assert keeper.bring_up()
    assert w.started == [daemon.session_log()]
    assert w.waited_with == "starter"  # a start that dies is noticed while waiting
    assert host.sessions == [(Session.STARTING, None), (Session.RUNNING, None)]
    assert host.started == 1


def test_a_running_session_is_used_as_it_is(monkeypatch, host, keeper):
    w = Waydroid(monkeypatch, RUNNING)
    assert keeper.bring_up()
    assert w.started == [] and w.thawed == 0
    assert host.sessions == [(Session.RUNNING, None)]
    assert host.started == 1


def test_a_frozen_container_is_thawed(monkeypatch, host, keeper):
    w = Waydroid(monkeypatch, FROZEN)
    assert keeper.bring_up()
    assert w.thawed == 1 and w.started == []
    assert host.sessions == [(Session.STARTING, None), (Session.RUNNING, None)]


def test_pcs_is_listened_for_only_once_the_session_is_up(monkeypatch, host, keeper):
    w = Waydroid(monkeypatch, STOPPED)
    order = []
    monkeypatch.setattr(
        daemon.waydroid, "wait_running", lambda *a, **k: order.append("wait") or w.status
    )
    real_start = host.start
    host.start = lambda: (order.append("listen"), real_start())
    keeper.bring_up()
    assert order == ["wait", "listen"]


@pytest.mark.parametrize(
    "setup, error",
    [
        ("uninitialized", "Waydroid isn't initialized"),
        ("not installed", "Waydroid isn't installed"),
        ("wont come up", "didn't come up"),
        ("thaw fails", "thawing the container failed"),
        ("cant listen", "can't listen for PCS: .*Address already in use"),
    ],
)
def test_a_failure_is_reported_as_the_session_phase(monkeypatch, host, keeper, setup, error):
    w = Waydroid(monkeypatch, STOPPED)
    match setup:
        case "uninitialized":
            w.status = UNINITIALIZED
        case "not installed":
            w.status_error = WaydroidError("Waydroid isn't installed")
        case "wont come up":
            w.wait_error = WaydroidError("the Waydroid session didn't come up in 120 s")
        case "thaw fails":
            w.status = FROZEN
            w.thaw_error = WaydroidError("thawing the container failed: denied")
        case "cant listen":
            host.start_error = OSError(98, "Address already in use")
    assert keeper.bring_up() is False
    assert keeper.failed
    session, reason = host.sessions[-1]
    assert session is Session.FAILED
    assert reason is not None and re.search(error, reason), reason


def test_the_uninitialized_message_says_what_to_run(monkeypatch, host, keeper):
    Waydroid(monkeypatch, UNINITIALIZED)
    keeper.bring_up()
    assert "sudo waydroid init" in host.sessions[-1][1]
    assert "recess android setup" in host.sessions[-1][1]


# --- keeping watch --------------------------------------------------------------------------


def test_the_session_ending_stops_the_daemon(monkeypatch, host, keeper, stops):
    w = running_keeper(monkeypatch, host, keeper)
    w.status = STOPPED
    assert keeper.check() is False
    assert host.sessions == [(Session.STOPPED, None)]
    assert stops == ["the Waydroid session stopped"]


def test_a_container_frozen_later_is_thawed(monkeypatch, host, keeper, stops):
    w = running_keeper(monkeypatch, host, keeper)
    host.connected = True
    w.status = FROZEN
    assert keeper.check() is True
    assert w.thawed == 1 and stops == []


def test_a_failed_thaw_later_is_only_a_warning(monkeypatch, host, keeper, stops):
    w = running_keeper(monkeypatch, host, keeper)
    host.connected = True
    w.status = FROZEN
    w.thaw_error = WaydroidError("thawing the container failed")
    assert keeper.check() is True
    assert stops == []


def test_a_status_that_fails_once_isnt_the_end(monkeypatch, host, keeper, stops):
    w = running_keeper(monkeypatch, host, keeper)
    w.status_error = WaydroidError("`waydroid status` didn't answer")
    assert keeper.check() is True
    assert stops == [] and host.sessions == []


# --- restarting a PCS that gave up ----------------------------------------------------------


def tick(keeper, clock, seconds: float) -> None:
    clock.now += seconds
    assert keeper.check()


def test_a_connected_pcs_is_left_alone(monkeypatch, host, keeper, clock):
    w = running_keeper(monkeypatch, host, keeper)
    host.connected = True
    for _ in range(5):
        tick(keeper, clock, 60)
    assert w.agent.restarts == 0


def test_pcs_that_gave_up_is_restarted_after_a_short_grace(monkeypatch, host, keeper, clock):
    """The session was up before us: PCS retries every 2 s, so a few seconds tell."""
    w = running_keeper(monkeypatch, host, keeper)
    tick(keeper, clock, 0)  # booted, PCS away: from now
    tick(keeper, clock, daemon.PCS_GRACE - 1)
    assert w.agent.restarts == 0
    tick(keeper, clock, 1)
    assert w.agent.restarts == 1


def test_nothing_is_restarted_before_android_has_booted(monkeypatch, host, keeper, clock):
    w = running_keeper(monkeypatch, host, keeper)
    w.agent.is_booted = False
    for _ in range(10):
        tick(keeper, clock, 60)
    assert w.agent.restarts == 0
    w.agent.is_booted = True
    tick(keeper, clock, 0)  # booted from here
    tick(keeper, clock, daemon.PCS_GRACE)
    assert w.agent.restarts == 1


def test_a_boot_we_started_gets_the_longer_grace(monkeypatch, host, keeper, clock):
    """PCS starts some time after boot completes: don't restart it while it's starting."""
    w = Waydroid(monkeypatch, STOPPED)
    assert keeper.bring_up()
    tick(keeper, clock, 0)
    tick(keeper, clock, daemon.PCS_GRACE_FRESH_BOOT - 1)
    assert w.agent.restarts == 0
    tick(keeper, clock, 1)
    assert w.agent.restarts == 1


def test_once_pcs_has_connected_a_later_loss_gets_the_short_grace(monkeypatch, host, keeper, clock):
    """PCS never reconnects after a disconnect: no point waiting long."""
    w = Waydroid(monkeypatch, STOPPED)
    assert keeper.bring_up()
    host.connected = True
    tick(keeper, clock, 5)
    host.connected = False
    tick(keeper, clock, 0)
    tick(keeper, clock, daemon.PCS_GRACE)
    assert w.agent.restarts == 1


def test_restarts_are_spaced_out(monkeypatch, host, keeper, clock):
    w = running_keeper(monkeypatch, host, keeper)
    tick(keeper, clock, 0)
    tick(keeper, clock, daemon.PCS_GRACE)
    assert w.agent.restarts == 1
    tick(keeper, clock, daemon.RESTART_BACKOFF - 1)
    assert w.agent.restarts == 1
    tick(keeper, clock, 1)
    assert w.agent.restarts == 2


def test_a_pcs_that_connects_after_the_restart_resets_the_wait(monkeypatch, host, keeper, clock):
    w = running_keeper(monkeypatch, host, keeper)
    tick(keeper, clock, 0)
    tick(keeper, clock, daemon.PCS_GRACE)
    host.connected = True
    tick(keeper, clock, 5)
    host.connected = False  # gone again, much later
    tick(keeper, clock, daemon.RESTART_BACKOFF)
    assert w.agent.restarts == 1  # a fresh grace first
    tick(keeper, clock, daemon.PCS_GRACE)
    assert w.agent.restarts == 2


def test_a_failed_restart_is_tried_again_at_the_next_check(monkeypatch, host, keeper, clock):
    w = running_keeper(monkeypatch, host, keeper)
    w.agent.error = AgentError("unreachable")
    tick(keeper, clock, 0)
    tick(keeper, clock, daemon.PCS_GRACE)
    assert w.agent.restarts == 0
    w.agent.error = None
    tick(keeper, clock, daemon.CHECK_INTERVAL)
    assert w.agent.restarts == 1


def test_a_new_container_ip_gets_a_new_agent(monkeypatch, host, keeper, clock):
    w = running_keeper(monkeypatch, host, keeper)
    w.status = Status("RUNNING", "RUNNING", "192.168.240.113", True)
    tick(keeper, clock, 0)
    tick(keeper, clock, daemon.PCS_GRACE)
    assert w.agents["192.168.240.113"].restarts == 1
    assert w.agent.restarts == 0


def test_without_an_ip_nothing_is_restarted(monkeypatch, host, keeper, clock):
    w = running_keeper(monkeypatch, host, keeper, Status("RUNNING", "RUNNING", None, True))
    for _ in range(5):
        tick(keeper, clock, 60)
    assert w.agents == {}


# --- restarting a PCS without a token -------------------------------------------------------


@pytest.fixture
def stuck(monkeypatch, host, keeper, clock):
    w = running_keeper(monkeypatch, host, keeper)
    host.connected = True
    host.user.android_accounts.accounts.add(account_email=EMAIL, auth_status="Ok")
    tick(keeper, clock, 0)  # the wait starts here
    return w


def test_pcs_without_a_token_is_restarted_after_a_while(stuck, keeper, clock):
    tick(keeper, clock, daemon.TOKEN_GRACE - 1)
    assert stuck.agent.restarts == 0
    tick(keeper, clock, 1)
    assert stuck.agent.restarts == 1


def test_a_token_that_comes_in_time_changes_nothing(stuck, host, keeper, clock):
    tick(keeper, clock, daemon.TOKEN_GRACE - 1)
    host.user.android_accounts.accounts[0].battlestar_consistency_token = "token"
    tick(keeper, clock, 600)
    assert stuck.agent.restarts == 0


def test_token_restarts_come_less_and_less_often(stuck, keeper, clock):
    times = []
    for _ in range(2 * 3600 // daemon.CHECK_INTERVAL):
        before = stuck.agent.restarts
        tick(keeper, clock, daemon.CHECK_INTERVAL)
        if stuck.agent.restarts > before:
            times.append(clock.now)
    gaps = [b - a for a, b in itertools.pairwise(times)]
    assert gaps == sorted(gaps)
    assert gaps[0] >= daemon.RESTART_BACKOFF
    assert daemon.TOKEN_BACKOFF_MAX <= gaps[-1] <= daemon.TOKEN_BACKOFF_MAX + 30


@pytest.mark.parametrize("use", ["game", "install"])
def test_nothing_in_use_is_interrupted_for_a_token(stuck, host, keeper, clock, use):
    if use == "game":
        host.running = ("com.example.game",)
    else:
        sessions = host.user.android_install_sessions.install_sessions
        sessions.add(package_name="com.example.game").downloading.SetInParent()
    tick(keeper, clock, 600)
    assert stuck.agent.restarts == 0
    host.running = ()
    host.user.ClearField("android_install_sessions")
    tick(keeper, clock, daemon.CHECK_INTERVAL)
    assert stuck.agent.restarts == 1


@pytest.mark.parametrize("accounts", ["none", "another", "refused"])
def test_an_account_still_to_be_added_is_not_a_missing_token(stuck, host, keeper, clock, accounts):
    info = host.user.android_accounts.accounts[0]
    match accounts:
        case "none":
            del host.user.android_accounts.accounts[:]
        case "another":
            info.account_email = "someone.else@example.com"
        case "refused":
            info.auth_status = "BadAuthentication"
    for _ in range(5):
        tick(keeper, clock, 60)
    assert stuck.agent.restarts == 0


def test_a_reconnected_pcs_gets_the_full_wait_for_its_token(stuck, host, keeper, clock):
    tick(keeper, clock, daemon.TOKEN_GRACE)
    host.connected = False
    tick(keeper, clock, 1)
    host.connected = True
    tick(keeper, clock, 200)  # the wait starts again
    assert stuck.agent.restarts == 1


# --- the keeper thread ----------------------------------------------------------------------


@pytest.mark.parametrize("connected", [True, False], ids=["pcs-there", "pcs-away"])
def test_run_checks_at_once_then_every_interval(monkeypatch, host, keeper, connected):
    """While PCS is away the interval is the boot one; either way, regular checks."""
    slow, fast = (0.05, 10) if connected else (10, 0.05)
    monkeypatch.setattr(daemon, "CHECK_INTERVAL", slow)
    monkeypatch.setattr(daemon, "BOOT_CHECK_INTERVAL", fast)
    host.connected = connected
    Waydroid(monkeypatch, RUNNING)
    checks = []
    real = keeper.check
    monkeypatch.setattr(keeper, "check", lambda: checks.append(1) or real())
    stop = threading.Event()
    t = threading.Thread(target=keeper.run, args=(stop,))
    t.start()
    try:
        threading.Event().wait(0.3)
    finally:
        stop.set()
        t.join(5)
    assert len(checks) >= 3  # the first at once, then one per interval


def test_run_ends_when_the_session_does(monkeypatch, host, keeper, stops):
    monkeypatch.setattr(daemon, "CHECK_INTERVAL", 0.01)
    w = Waydroid(monkeypatch, RUNNING)
    host.connected = True
    stop = threading.Event()
    t = threading.Thread(target=keeper.run, args=(stop,))
    t.start()
    w.status = STOPPED
    t.join(5)
    assert not t.is_alive()
    assert stops == ["the Waydroid session stopped"]


def test_a_failed_bring_up_lingers_then_stops_the_daemon(monkeypatch, host, keeper, stops):
    monkeypatch.setattr(daemon, "FAILED_LINGER", 0.1)
    Waydroid(monkeypatch, UNINITIALIZED)
    keeper.run(threading.Event())
    assert stops == ["Android couldn't be brought up"]


def test_a_daemon_stopped_while_lingering_isnt_stopped_twice(monkeypatch, host, keeper, stops):
    monkeypatch.setattr(daemon, "FAILED_LINGER", 5)
    Waydroid(monkeypatch, UNINITIALIZED)
    stop = threading.Event()
    stop.set()
    keeper.run(stop)
    assert stops == []


# --- what "running" waits for ---------------------------------------------------------------


@pytest.mark.parametrize(
    "bridge, settled, ready",
    [(False, True, False), (True, False, False), (True, True, True)],
    ids=["no-bridge", "network-settling", "both"],
)
def test_running_waits_for_the_bridge_and_a_settled_network(monkeypatch, bridge, settled, ready):
    def bridge_address(interface=None):
        if not bridge:
            raise OSError(19, "No such device")
        return "192.168.240.1"

    monkeypatch.setattr(daemon.pcs, "bridge_address", bridge_address)
    monkeypatch.setattr(daemon.waydroid, "network_settled", lambda: settled)
    assert daemon._network_ready() is ready


def test_bring_up_waits_with_the_network_check(monkeypatch, host, keeper):
    w = Waydroid(monkeypatch, STOPPED)
    readies = []
    monkeypatch.setattr(
        daemon.waydroid,
        "wait_running",
        lambda ready, *a, **k: readies.append(ready) or w.status,
    )
    keeper.bring_up()
    assert readies == [daemon._network_ready]
