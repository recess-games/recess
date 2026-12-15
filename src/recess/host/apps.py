"""Follows what our service in Android reports (android/agent.py). PCS's own list can't tell a
game from a package with nothing to open, and says nothing about what's running.
"""

import logging
import threading
from collections.abc import Callable

from recess.android import boot, translation
from recess.android.agent import Agent, AgentError, AgentState
from recess.host.pcs_host import InstalledApp, PcsHost, Session

log = logging.getLogger(__name__)

RETRY_INTERVAL = 1  # Android isn't up yet, or the connection ended


class AndroidWatcher:
    """Keeps `host` current while the session runs. `agent` gives the keeper's current Agent
    (None until the session has an address)."""

    def __init__(self, host: PcsHost, agent: Callable[[], Agent | None]):
        self._host = host
        self._agent = agent
        self._warned = False

    def run(self, stop: threading.Event) -> None:
        while True:
            self.follow(stop)
            if stop.wait(RETRY_INTERVAL):
                return

    def follow(self, stop: threading.Event) -> None:
        """One connection, for as long as it lasts."""
        agent = self._agent()
        if agent is None or self._host.state().session != Session.RUNNING:
            return
        try:
            for state in agent.watch():
                if stop.is_set():
                    return
                self._warned = False
                self._report(state)
        except AgentError as e:
            # Normal while Android boots. With PCS there, Android is up and should answer.
            if self._host.connected and not self._warned:
                self._warned = True
                log.warning("%s. Is Recess's Android image up to date?", e)
            else:
                log.debug("%s", e)

    def _report(self, state: AgentState) -> None:
        host = self._host
        host.set_boot(boot.progress(state))
        supported = translation.arm_translation(state.native_bridge, state.abis)
        if supported is not None:
            host.set_arm_translation(supported)
        host.set_apps(
            tuple(InstalledApp(g.package, g.version_code, g.installed_ms) for g in state.games),
            state.running,
        )
