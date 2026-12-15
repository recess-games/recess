"""The Waydroid session from the user's side: parsing `waydroid status`,
starting the session detached, thawing over D-Bus, waiting for it to come up. Fake `waydroid`
and `gdbus` executables on PATH stand in for the real ones."""

import os
import time

import pytest

from recess.android import waydroid
from recess.android.waydroid import Status, WaydroidError, parse_status
from tests.support import calls, fake_tool

RUNNING = """Session:\tRUNNING
Container:\tRUNNING
Vendor type:\tMAINLINE
IP address:\t192.168.240.112
Session user:\tuser(1000)
Wayland display:\twayland-1
"""
STOPPED = "Session:\tSTOPPED\nVendor type:\tMAINLINE\n"
FROZEN = RUNNING.replace("Container:\tRUNNING", "Container:\tFROZEN")


# --- parsing --------------------------------------------------------------------------------


def test_a_running_session():
    st = parse_status(RUNNING)
    assert st == Status("RUNNING", "RUNNING", "192.168.240.112", True)
    assert st.running and not st.frozen


def test_a_stopped_session():
    st = parse_status(STOPPED)
    assert st == Status("STOPPED", "STOPPED", None, True)
    assert not st.running


def test_a_frozen_container():
    st = parse_status(FROZEN)
    assert st.running and st.frozen


def test_an_uninitialized_waydroid():
    st = parse_status('Waydroid is not initialized, run "waydroid init"\n')
    assert not st.initialized and not st.running


def test_a_status_that_died_halfway_is_an_error_not_uninitialized():
    """Waydroid rewrites its config in place; a status reading it meanwhile prints the
    Session line, then dies on the missing vendor type."""
    with pytest.raises(WaydroidError, match="printed no status"):
        parse_status("Session:\tSTOPPED\n")


def test_an_unknown_ip_is_none():
    assert parse_status(RUNNING.replace("192.168.240.112", "UNKNOWN")).ip is None


@pytest.mark.parametrize("text", ["", "[gbinder] Service manager has appeared\n"])
def test_nothing_parseable_is_an_error(text):
    with pytest.raises(WaydroidError, match="printed no status"):
        parse_status(text)


def test_values_may_contain_colons():
    text = "Wayland display:\twayland:1\nSession:\tRUNNING\nVendor type:\tMAINLINE\n"
    assert parse_status(text).running


# --- status ---------------------------------------------------------------------------------


def test_status_runs_waydroid_status(tools):
    fake_tool(tools, "waydroid", f"print({RUNNING!r}, end='')\n")
    assert waydroid.status().running
    assert calls(tools, "waydroid") == ["status"]


# A waydroid whose status fails the first N times (N in here/fail, decremented per call) the
# way a config rewrite makes it fail: the Session line, then a traceback.
FLAKY = f"""
fail = here / "fail"
n = int(fail.read_text()) if fail.exists() else 0
if n > 0:
    fail.write_text(str(n - 1))
    print("Session:\\tSTOPPED")
    sys.stderr.write("Traceback (most recent call last):\\nKeyError: 'vendor_type'\\n")
    sys.exit(1)
print({STOPPED!r}, end="")
"""


@pytest.fixture
def flaky(tools, monkeypatch):
    monkeypatch.setattr(waydroid, "STATUS_RETRY", 0.01)
    fake_tool(tools, "waydroid", FLAKY)
    return tools


def test_a_status_that_fails_now_and_then_is_tried_again(flaky):
    (flaky / "fail").write_text("2")
    st = waydroid.status()
    assert st.initialized and not st.running
    assert len(calls(flaky, "waydroid")) == 3


def test_a_status_that_keeps_failing_says_why(flaky):
    (flaky / "fail").write_text("10")
    with pytest.raises(WaydroidError, match="printed no status: KeyError: 'vendor_type'"):
        waydroid.status()
    assert len(calls(flaky, "waydroid")) == waydroid.STATUS_TRIES


def test_an_uninitialized_waydroid_from_status(tools):
    fake_tool(tools, "waydroid", "print('Waydroid is not initialized, run \"waydroid init\"')\n")
    assert not waydroid.status().initialized
    assert len(calls(tools, "waydroid")) == 1  # an answer, not a failure: asked once


def test_status_without_waydroid(no_tools):
    with pytest.raises(WaydroidError, match="isn't installed"):
        waydroid.status()


def test_status_that_hangs(tools, monkeypatch):
    monkeypatch.setattr(waydroid, "STATUS_TIMEOUT", 0.3)
    fake_tool(tools, "waydroid", "time.sleep(10)\n")
    with pytest.raises(WaydroidError, match="didn't answer"):
        waydroid.status()


# --- starting the session -------------------------------------------------------------------


def test_start_session_runs_detached_and_logs(tools, tmp_path):
    fake_tool(tools, "waydroid", "print('[gbinder] starting'); print('Android is ready')\n")
    log_path = tmp_path / "logs" / "session.log"
    proc = waydroid.start_session(log_path)
    assert proc.wait(5) == 0
    assert calls(tools, "waydroid") == ["session start"]
    assert log_path.read_text().splitlines() == ["[gbinder] starting", "Android is ready"]


def test_the_session_has_its_own_process_session(tools, tmp_path):
    """So stopping whoever started it (the daemon, a terminal) doesn't stop Waydroid."""
    fake_tool(tools, "waydroid", "time.sleep(5)\n")
    proc = waydroid.start_session(tmp_path / "session.log")
    try:
        assert os.getsid(proc.pid) == proc.pid
        assert os.getsid(proc.pid) != os.getsid(0)
    finally:
        proc.kill()
        proc.wait()


def test_start_session_without_waydroid(no_tools, tmp_path):
    with pytest.raises(WaydroidError, match="isn't installed"):
        waydroid.start_session(tmp_path / "session.log")


# --- thawing --------------------------------------------------------------------------------


def test_thaw_calls_the_container_service(tools):
    fake_tool(tools, "gdbus", "print('()')\n")
    waydroid.thaw()
    assert calls(tools, "gdbus") == [
        (
            "call --system --dest id.waydro.Container --object-path /ContainerManager "
            "--method id.waydro.ContainerManager.Unfreeze"
        )
    ]


def test_a_failed_thaw_says_why(tools):
    fake_tool(tools, "gdbus", "sys.stderr.write('Error: no such name\\n'); sys.exit(1)\n")
    with pytest.raises(WaydroidError, match="thawing the container failed: Error: no such name"):
        waydroid.thaw()


def test_thaw_without_gdbus(no_tools):
    with pytest.raises(WaydroidError, match="gdbus isn't installed"):
        waydroid.thaw()


# --- waiting for the session ----------------------------------------------------------------


def statuses(monkeypatch, *texts: str) -> list[int]:
    """waydroid.status() answers each text in turn, then the last one forever."""
    seen = [0]

    def status() -> Status:
        seen[0] += 1
        return parse_status(texts[min(seen[0], len(texts)) - 1])

    monkeypatch.setattr(waydroid, "status", status)
    return seen


def test_wait_running_returns_once_running_and_ready(monkeypatch):
    seen = statuses(monkeypatch, STOPPED, STOPPED, RUNNING)
    ready = iter([False, True])
    st = waydroid.wait_running(lambda: next(ready), timeout=5, poll=0.01)
    assert st.running and st.ip == "192.168.240.112"
    assert seen[0] == 4  # running at 3, but not ready until 4


def test_a_frozen_container_is_not_running_enough(monkeypatch):
    statuses(monkeypatch, FROZEN)
    with pytest.raises(WaydroidError, match="didn't come up in 0 s"):
        waydroid.wait_running(lambda: True, timeout=0.2, poll=0.01)


def test_wait_running_times_out(monkeypatch):
    statuses(monkeypatch, STOPPED)
    t0 = time.monotonic()
    with pytest.raises(WaydroidError, match="didn't come up"):
        waydroid.wait_running(lambda: True, timeout=0.3, poll=0.01)
    assert time.monotonic() - t0 < 2


def test_a_session_start_that_exits_is_a_failure_with_its_reason(tools, tmp_path, monkeypatch):
    statuses(monkeypatch, STOPPED)
    fake_tool(
        tools,
        "waydroid",
        "print('[gbinder] starting'); print('ERROR: WayDroid session is stopped'); sys.exit(1)\n",
    )
    log_path = tmp_path / "session.log"
    starter = waydroid.start_session(log_path)
    starter.wait(5)
    with pytest.raises(WaydroidError, match="didn't start: ERROR: WayDroid session is stopped"):
        waydroid.wait_running(lambda: True, 5, starter, log_path, poll=0.01)


def test_a_start_without_output_still_fails_clearly(tools, tmp_path, monkeypatch):
    statuses(monkeypatch, STOPPED)
    fake_tool(tools, "waydroid", "sys.exit(1)\n")
    log_path = tmp_path / "session.log"
    starter = waydroid.start_session(log_path)
    starter.wait(5)
    with pytest.raises(WaydroidError, match="didn't start: no output"):
        waydroid.wait_running(lambda: True, 5, starter, log_path, poll=0.01)


def test_a_failing_status_while_starting_is_waited_out(monkeypatch):
    """Starting the session rewrites Waydroid's config: status fails meanwhile."""
    seen = statuses(monkeypatch, STOPPED, "Session:\tSTOPPED\n", RUNNING)
    st = waydroid.wait_running(lambda: True, timeout=5, poll=0.01)
    assert st.running and seen[0] == 3


def test_waydroid_missing_while_waiting_is_a_failure_at_once(monkeypatch):
    def gone():
        raise waydroid._Fatal("Waydroid isn't installed")

    monkeypatch.setattr(waydroid, "status", gone)
    with pytest.raises(WaydroidError, match="isn't installed"):
        waydroid.wait_running(lambda: True, timeout=5, poll=0.01)


# --- the environment Waydroid runs in -------------------------------------------------------


def test_waydroid_runs_without_an_activated_venv(monkeypatch, tmp_path):
    """`waydroid` is `#!/usr/bin/env python3`: a venv first on PATH would run it on a Python
    without dbus."""
    venv = tmp_path / "venv"
    monkeypatch.setenv("VIRTUAL_ENV", str(venv))
    monkeypatch.setenv("VIRTUAL_ENV_PROMPT", "venv")
    monkeypatch.setenv("PYTHONPATH", "/somewhere")
    monkeypatch.setenv("PATH", f"{venv}/bin:/usr/local/bin:/usr/bin")
    monkeypatch.setattr(waydroid.sys, "prefix", waydroid.sys.base_prefix)  # not run from a venv
    env = waydroid.host_env()
    assert env["PATH"] == "/usr/local/bin:/usr/bin"
    assert "VIRTUAL_ENV" not in env and "VIRTUAL_ENV_PROMPT" not in env
    assert "PYTHONPATH" not in env


def test_our_own_venv_is_left_out_even_if_not_activated(monkeypatch, tmp_path):
    ours = tmp_path / "ours"
    monkeypatch.delenv("VIRTUAL_ENV", raising=False)
    monkeypatch.setattr(waydroid.sys, "prefix", str(ours))
    monkeypatch.setenv("PATH", f"/usr/bin:{ours}/bin/")
    assert waydroid.host_env()["PATH"] == "/usr/bin"


def test_without_a_venv_path_is_untouched(monkeypatch):
    monkeypatch.delenv("VIRTUAL_ENV", raising=False)
    monkeypatch.setattr(waydroid.sys, "prefix", waydroid.sys.base_prefix)
    monkeypatch.setenv("PATH", f"{waydroid.sys.base_prefix}/bin:/usr/bin")
    assert waydroid.host_env()["PATH"] == f"{waydroid.sys.base_prefix}/bin:/usr/bin"


def test_status_and_start_use_that_environment(tools, tmp_path, monkeypatch):
    monkeypatch.setenv("VIRTUAL_ENV", "/some/venv")
    fake_tool(
        tools,
        "waydroid",
        "(here / 'env').open('a').write(os.environ.get('VIRTUAL_ENV', '-') + '\\n')\n"
        f"print({STOPPED!r}, end='')\n",
    )
    waydroid.status()
    waydroid.start_session(tmp_path / "session.log").wait(5)
    assert (tools / "env").read_text().splitlines() == ["-", "-"]


# --- Waydroid's network settling (the store waits for it) -----------------------------------

UP = ["BROADCAST", "MULTICAST", "UP", "LOWER_UP"]
V4 = {"family": "inet", "local": "192.168.240.1", "scope": "global"}
LINK_LOCAL = {"family": "inet6", "local": "fe80::1", "scope": "link"}


def links(bridge_flags=UP, addrs=(V4, LINK_LOCAL), veth_flags=UP, veth_master="waydroid0"):
    """`ip -j addr`, as it is once Waydroid has set up its network (by default)."""
    return [
        {"ifname": "lo", "flags": ["LOOPBACK", "UP", "LOWER_UP"], "addr_info": []},
        {"ifname": "waydroid0", "flags": list(bridge_flags), "addr_info": list(addrs)},
        {"ifname": "vethAWOKhN", "flags": list(veth_flags), "master": veth_master},
    ]


def test_a_settled_network():
    assert waydroid.network_settled(links())


@pytest.mark.parametrize(
    "state",
    [
        [],
        links(bridge_flags=["BROADCAST", "MULTICAST", "UP"]),
        links(addrs=(LINK_LOCAL,)),
        links(addrs=(V4,)),
        links(addrs=(V4, {**LINK_LOCAL, "tentative": True})),
        links(addrs=(V4, {**LINK_LOCAL, "scope": "global"})),
        links(veth_flags=["BROADCAST", "MULTICAST"]),
        links(veth_master="br0"),
    ],
    ids=[
        "no-bridge",
        "bridge-no-carrier",
        "no-ipv4",
        "no-link-local",
        "link-local-tentative",
        "only-a-global-ipv6",
        "veth-down",
        "veth-elsewhere",
    ],
)
def test_still_settling(state):
    assert not waydroid.network_settled(state)


def test_network_read_from_ip(tools):
    import json

    fake_tool(tools, "ip", f"print({json.dumps(links())!r})\n")
    assert waydroid.network_settled()
    assert calls(tools, "ip") == ["-j addr"]


@pytest.mark.parametrize("body", ["print('not json')\n", "sys.exit(1)\n", "print('{}')\n"])
def test_unreadable_network_is_not_settled(tools, body):
    fake_tool(tools, "ip", body)
    assert not waydroid.network_settled()


def test_no_ip_tool_is_not_settled(no_tools):
    assert not waydroid.network_settled()


@pytest.mark.parametrize("failure", [None, "no session bus"])
def test_stop_session(monkeypatch, failure):
    ran = []

    class Result:
        returncode = 1 if failure else 0
        stderr = failure or ""

    monkeypatch.setattr(waydroid.subprocess, "run", lambda cmd, **kw: ran.append(cmd) or Result)
    if failure:
        with pytest.raises(WaydroidError, match=failure):
            waydroid.stop_session()
    else:
        waydroid.stop_session()
    assert ran == [["waydroid", "session", "stop"]]
