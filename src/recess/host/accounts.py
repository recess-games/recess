"""Adds the signed-in account to Android whenever it's missing. Runs in the daemon, on its own
thread: state subscribers mustn't make requests.
"""

import logging
import queue
import threading
from collections.abc import Callable

from recess.core import credentials, tokenbootstrap
from recess.core.credentials import Credentials
from recess.core.http import RequestError
from recess.host.pcs import Disconnected
from recess.host.pcs_host import AndroidState, PcsHost
from recess.host.pcs_host import RequestError as PcsRequestError
from recess.host.readiness import account, live
from recess.proto.defs.play.games.battlestar.service.v1.proto import ipc_pb2

log = logging.getLogger(__name__)

Failure = ipc_pb2.AccountsChangeFailure
# Worth another try with a new code; anything else (UNKNOWN) ends the attempts.
RETRYABLE = {Failure.NETWORK_ERROR, Failure.SERVICE_UNAVAILABLE, Failure.INTERNAL_ERROR}
RETRY_DELAY = 0.1  # between add attempts
# These mean the refresh token is no good, and only signing in again helps.
BAD_CREDENTIALS = {400, 401, 403, 404}
CODE_MAX_DELAY = 3600
SEND_TIMEOUT = 30
RESULT_TIMEOUT = 120

type AuthCode = Callable[[str, str], str]


class _Stopped(Exception):
    pass


class _Gone(Exception):
    """PCS went away mid-attempt: try again once it's back."""


class AccountAdder:
    """Watches the host's state; when Android user 0 has a device id but not the signed-in
    account (or has it with bad authentication), adds it."""

    def __init__(
        self,
        host: PcsHost,
        load_credentials: Callable[[], Credentials | None] = credentials.load,
        auth_code: AuthCode = tokenbootstrap.android_auth_code,
    ):
        self._host = host
        self._load_credentials = load_credentials
        self._auth_code = auth_code
        self._changes: queue.Queue[AndroidState | None] = queue.Queue()
        self._stop = threading.Event()
        # (device id, email) pairs whose attempts ended: tried again only on another device
        # (Android wiped) or account (signed in again).
        self._given_up: set[tuple[str, str]] = set()
        self._no_credentials_logged = False

    def stop(self) -> None:
        self._stop.set()
        self._changes.put(None)

    def run(self) -> None:
        """The adder's thread, until stop()."""
        unsubscribe = self._host.subscribe(self._changes.put)
        try:
            while not self._stop.is_set():
                creds = self._wanted(self._host.state())
                if creds is not None:
                    try:
                        self._add(creds)
                    except _Stopped:
                        return
                    except _Gone:
                        log.info("PCS went away while adding the account: trying again later")
                if self._changes.get() is None:
                    return
        finally:
            unsubscribe()

    def _wanted(self, state: AndroidState) -> Credentials | None:
        """The credentials to add, if this state calls for adding them."""
        # Only once PCS has reported the accounts: before that, "missing" means nothing.
        if not live(state) or state.device_id is None or state.user is None:
            return None
        if not state.user.HasField("android_accounts"):
            return None
        creds = self._credentials()
        if creds is None or account(state, creds.email) is not None:
            return None
        if (state.device_id, creds.email) in self._given_up:
            return None
        return creds

    def _credentials(self) -> Credentials | None:
        try:
            creds = self._load_credentials()
        except ValueError as e:
            creds = None
            reason = str(e)
        else:
            reason = "not signed in"
        if creds is None:
            if not self._no_credentials_logged:
                log.warning("can't add the account to Android: %s", reason)
                self._no_credentials_logged = True
            return None
        self._no_credentials_logged = False
        return creds

    def _add(self, creds: Credentials) -> None:
        """One device's attempts: each with a new code, until the account is there or a
        failure ends them."""
        device_id = self._host.state().device_id
        if device_id is None:
            raise _Gone
        email = creds.email
        log.info("adding the signed-in account to Android")
        while True:
            code = self._code(creds.refresh_token, device_id)
            if code is None:
                break
            self._drain()  # from here on, only what follows this attempt
            self._send(email, code)
            result = self._result(email)
            if result is None:
                log.info("the account is in Android")
                return
            if result in RETRYABLE:
                log.warning("adding the account failed (%s): trying again", _reason(result))
                self._sleep(RETRY_DELAY)
                continue
            log.error("adding the account failed (%s): giving up", _reason(result))
            break
        self._given_up.add((device_id, email))

    def _code(self, refresh_token: str, device_id: str) -> str | None:
        """A new auth code, retried until there is one; None when the refresh token is refused."""
        attempt = 1
        while True:
            try:
                return self._auth_code(refresh_token, device_id)
            except RequestError as e:
                if e.status in BAD_CREDENTIALS:
                    log.error("Google refused the sign-in (%s): run `recess login` again", e)
                    return None
                error: Exception = e
            except OSError as e:
                error = e
            delay = min(2 ** (attempt - 1), CODE_MAX_DELAY)  # 1 s, 2 s, 4 s, … before the next
            log.warning("getting an Android auth code: %s; again in %s s", error, delay)
            self._sleep(delay)
            attempt += 1

    def _send(self, email: str, code: str) -> None:
        datagram = ipc_pb2.Datagram()
        request = datagram.add_account_request
        request.email = email
        request.auth_code = code
        request.user_id.SetInParent()  # user 0: an empty id
        try:
            self._host.request(datagram, SEND_TIMEOUT)
        except Disconnected as e:
            raise _Gone from e
        except (PcsRequestError, TimeoutError) as e:
            # The result still comes through the state, if at all: wait for it all the same.
            log.warning("sending the account to PCS: %s", e)

    def _result(self, email: str) -> int | None:
        """None once the account is there and usable; else the failure reason. The first
        state after sending may still carry a failure from before: that one is skipped."""
        first = True
        while True:
            try:
                state = self._changes.get(timeout=RESULT_TIMEOUT)
            except queue.Empty:
                log.error("no result from Android after %s s", RESULT_TIMEOUT)
                return Failure.UNKNOWN
            if state is None:
                raise _Stopped
            if not live(state) or state.user is None:
                raise _Gone
            if account(state, email) is not None:
                return None
            stale, first = first, False
            for failure in state.user.accounts_change_failures:
                if failure.account_email == email and failure.change_type == Failure.ADD:
                    if stale:
                        log.debug("a failure from before: %s", _reason(failure.failure_reason))
                        break
                    return failure.failure_reason

    def _drain(self) -> None:
        while True:
            try:
                if self._changes.get_nowait() is None:
                    raise _Stopped
            except queue.Empty:
                return

    def _sleep(self, seconds: float) -> None:
        if self._stop.wait(seconds):
            raise _Stopped


def _reason(reason: int) -> str:
    return Failure.FailureReason.Name(reason)
