"""Adding the signed-in account to Android, as the official service does:
when, what is sent, and how failures are retried. The host, the credentials and tokenbootstrap
are fakes; the adder runs on its own thread, as in the daemon."""

import http.client
import logging
import threading
from collections.abc import Callable

import pytest

from recess.core.credentials import Credentials
from recess.core.http import RequestError
from recess.host import accounts
from recess.host.accounts import AccountAdder
from recess.host.pcs import Disconnected
from recess.host.pcs_host import AndroidState, Session, UnknownMessage
from recess.proto.defs.play.games.battlestar.service.v1.proto import ipc_pb2
from tests.support import wait_for

EMAIL = "me@example.com"
REFRESH = "1//refresh"
DEVICE_ID = 1234567890123456789
OTHER_DEVICE_ID = 1234567890
Failure = ipc_pb2.AccountsChangeFailure


def user(
    device_id: int = DEVICE_ID,
    accounts_: list[tuple[str, str]] | None = None,
    failures: list[int] | None = None,
    reported: bool = True,
) -> ipc_pb2.AndroidUserState:
    """User 0: (email, auth status) accounts, failures to add EMAIL with these reasons."""
    out = ipc_pb2.AndroidUserState()
    out.phonesky_readiness_state.device_id = device_id
    if reported:
        out.android_accounts.SetInParent()
    for email, status in accounts_ or []:
        out.android_accounts.accounts.add(
            account_email=email, auth_status=status, battlestar_consistency_token="token"
        )
    for reason in failures or []:
        out.accounts_change_failures.add(
            account_email=EMAIL, change_type=Failure.ADD, failure_reason=reason
        )
    return out


def live(user_state: ipc_pb2.AndroidUserState | None) -> AndroidState:
    return AndroidState(True, user_state, None, session=Session.RUNNING)


SIGNED_IN = live(user(accounts_=[(EMAIL, "Ok")]))


class Host:
    """The PcsHost the adder sees: a state that tests change, and the requests it was sent.
    `answer` runs for each request (on the adder's thread), like PCS acting on it."""

    def __init__(self):
        self.current = AndroidState(False, None, None)
        self.sent: list[ipc_pb2.Datagram] = []
        self.answer: Callable[[ipc_pb2.Datagram], None] = lambda d: None
        self.request_error: Exception | None = None
        self._subscribers: list = []
        self._lock = threading.Lock()

    def subscribe(self, callback):
        self._subscribers.append(callback)
        return lambda: self._subscribers.remove(callback)

    def state(self) -> AndroidState:
        return self.current

    def publish(self, state: AndroidState) -> None:
        self.current = state
        for callback in list(self._subscribers):
            callback(state)

    def request(self, datagram, timeout=30):
        with self._lock:
            self.sent.append(datagram)
        if self.request_error is not None:
            raise self.request_error
        self.answer(datagram)
        return []

    @property
    def adds(self) -> list[ipc_pb2.AddAccountRequest]:
        with self._lock:
            return [d.add_account_request for d in self.sent]


class Codes:
    """tokenbootstrap: a new code per call, or the scripted errors first."""

    def __init__(self):
        self.calls: list[tuple[str, str]] = []
        self.errors: list[Exception] = []

    def __call__(self, refresh_token: str, device_id: str) -> str:
        self.calls.append((refresh_token, device_id))
        if self.errors:
            raise self.errors.pop(0)
        return f"code-{len(self.calls)}"


class Adder(AccountAdder):
    """Sleeps are recorded, not waited (still ending at stop())."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.slept: list[float] = []

    def _sleep(self, seconds: float) -> None:
        self.slept.append(seconds)
        super()._sleep(0)


@pytest.fixture
def host():
    return Host()


@pytest.fixture
def codes():
    return Codes()


@pytest.fixture
def creds():
    """What the credentials file holds; tests may change it."""
    return {"value": Credentials(EMAIL, REFRESH)}


@pytest.fixture
def adder(host, codes, creds):
    made = Adder(host, load_credentials=lambda: creds["value"], auth_code=codes)
    thread = threading.Thread(target=made.run, daemon=True)
    thread.start()
    assert wait_for(lambda: host._subscribers)
    yield made
    made.stop()
    thread.join(5)
    assert not thread.is_alive()


def settle() -> None:
    """Give the adder's thread a moment to (not) act."""
    threading.Event().wait(0.1)


# --- when -----------------------------------------------------------------------------------


def test_the_missing_account_is_added(host, codes, adder):
    host.answer = lambda d: host.publish(SIGNED_IN)
    host.publish(live(user()))
    assert wait_for(lambda: host.adds)
    settle()
    assert codes.calls == [(REFRESH, str(DEVICE_ID))]  # the device id in decimal
    (add,) = host.adds
    assert add.email == EMAIL and add.auth_code == "code-1"
    assert add.HasField("user_id") and add.user_id.id == 0  # user 0, sent as an empty id


def test_the_add_request_on_the_wire(host, adder):
    host.publish(live(user()))
    assert wait_for(lambda: host.sent)
    (datagram,) = host.sent
    assert datagram.WhichOneof("request_body") == "add_account_request"
    assert (
        datagram.add_account_request.SerializeToString()
        == ipc_pb2.AddAccountRequest(
            email=EMAIL, auth_code="code-1", user_id={}
        ).SerializeToString()
    )


def test_an_account_already_there_is_left_alone(host, codes, adder):
    host.publish(SIGNED_IN)
    settle()
    assert host.sent == [] and codes.calls == []


def test_an_account_already_there_when_the_adder_starts(host, codes, creds):
    host.current = SIGNED_IN
    made = Adder(host, load_credentials=lambda: creds["value"], auth_code=codes)
    thread = threading.Thread(target=made.run, daemon=True)
    thread.start()
    settle()
    made.stop()
    thread.join(5)
    assert host.sent == []


def test_a_state_that_was_there_before_the_adder_counts(host, codes, creds):
    """The daemon may start the adder after PCS already reported: it acts at once."""
    host.current = live(user())
    made = Adder(host, load_credentials=lambda: creds["value"], auth_code=codes)
    thread = threading.Thread(target=made.run, daemon=True)
    thread.start()
    try:
        assert wait_for(lambda: host.adds)
    finally:
        made.stop()
        thread.join(5)


def test_other_accounts_dont_stop_it(host, adder):
    host.publish(live(user(accounts_=[("someone@example.com", "Ok")])))
    assert wait_for(lambda: host.adds)


def test_an_account_with_bad_authentication_is_added_again(host, adder):
    host.publish(live(user(accounts_=[(EMAIL, "BadAuthentication")])))
    assert wait_for(lambda: host.adds)


@pytest.mark.parametrize(
    "state",
    [
        live(None),
        live(user(device_id=0)),
        live(user(reported=False)),
        AndroidState(False, user(), None, session=Session.RUNNING),
        AndroidState(True, user(), None, session=Session.STARTING),
    ],
    ids=["no-user-state", "no-device-id", "accounts-not-reported", "pcs-away", "not-running"],
)
def test_nothing_is_sent_before_android_can_take_it(host, codes, adder, state):
    host.publish(state)
    settle()
    assert host.sent == [] and codes.calls == []


def test_not_signed_in_sends_nothing_and_says_so_once(host, codes, adder, creds, caplog):
    creds["value"] = None
    with caplog.at_level(logging.WARNING, "recess.host.accounts"):
        host.publish(live(user()))
        host.publish(live(user()))
        settle()
    assert host.sent == [] and codes.calls == []
    assert [r.message for r in caplog.records] == [
        "can't add the account to Android: not signed in"
    ]


def test_signing_in_later_adds_it(host, adder, creds):
    creds["value"] = None
    host.publish(live(user()))
    settle()
    creds["value"] = Credentials(EMAIL, REFRESH)
    host.publish(live(user()))
    assert wait_for(lambda: host.adds)


def test_a_corrupt_credentials_file_sends_nothing(host, codes, creds, caplog):
    def corrupt():
        raise ValueError("credentials file has no valid 'email'")

    made = Adder(host, load_credentials=corrupt, auth_code=codes)
    thread = threading.Thread(target=made.run, daemon=True)
    with caplog.at_level(logging.WARNING, "recess.host.accounts"):
        thread.start()
        assert wait_for(lambda: host._subscribers)
        host.publish(live(user()))
        settle()
    made.stop()
    thread.join(5)
    assert host.sent == []
    assert "no valid 'email'" in caplog.text


# --- results --------------------------------------------------------------------------------


def test_once_added_it_isnt_added_again(host, codes, adder):
    host.answer = lambda d: host.publish(SIGNED_IN)
    host.publish(live(user()))
    assert wait_for(lambda: host.adds)
    host.publish(SIGNED_IN)
    settle()
    assert len(host.adds) == 1 and len(codes.calls) == 1


@pytest.mark.parametrize(
    "reason", [Failure.NETWORK_ERROR, Failure.SERVICE_UNAVAILABLE, Failure.INTERNAL_ERROR]
)
def test_a_retryable_failure_is_retried_with_a_new_code(host, codes, adder, reason):
    results = [live(user()), live(user(failures=[reason])), SIGNED_IN]

    def answer(datagram):
        host.publish(results.pop(0))  # the first state after sending: no news yet
        if results and len(host.adds) == 1:
            host.publish(results.pop(0))

    host.answer = answer
    host.publish(live(user()))
    assert wait_for(lambda: len(host.adds) == 2)
    settle()
    assert [a.auth_code for a in host.adds] == ["code-1", "code-2"]
    assert len(codes.calls) == 2
    assert accounts.RETRY_DELAY in adder.slept


def test_a_failure_from_before_is_skipped(host, codes, adder):
    """The first state after sending may still carry an old failure: not this attempt's."""
    old = live(user(failures=[Failure.UNKNOWN]))
    states = [old, SIGNED_IN]
    host.answer = lambda d: [host.publish(s) for s in states]
    host.publish(live(user()))
    assert wait_for(lambda: host.adds)
    settle()
    assert len(host.adds) == 1  # it waited, and saw the account arrive


def test_a_fatal_failure_ends_the_attempts(host, codes, adder, caplog):
    fatal = live(user(failures=[Failure.UNKNOWN]))
    host.answer = lambda d: [host.publish(live(user())), host.publish(fatal)]
    with caplog.at_level(logging.ERROR, "recess.host.accounts"):
        host.publish(live(user()))
        assert wait_for(lambda: host.adds)
        settle()
        host.publish(live(user()))  # the same device: no more tries
        settle()
    assert len(host.adds) == 1
    assert "UNKNOWN): giving up" in caplog.text


def test_a_new_device_id_tries_again_after_giving_up(host, codes, adder):
    """Android was wiped: a new device, a new chance."""
    fatal = live(user(failures=[Failure.UNKNOWN]))
    host.answer = lambda d: [host.publish(live(user())), host.publish(fatal)]
    host.publish(live(user()))
    assert wait_for(lambda: len(host.adds) == 1)
    settle()
    host.answer = lambda d: host.publish(live(user(OTHER_DEVICE_ID, [(EMAIL, "Ok")])))
    host.publish(live(user(OTHER_DEVICE_ID)))
    assert wait_for(lambda: len(host.adds) == 2)
    assert codes.calls[-1] == (REFRESH, str(OTHER_DEVICE_ID))


def test_no_result_in_time_ends_the_attempts(host, codes, adder, monkeypatch):
    monkeypatch.setattr(accounts, "RESULT_TIMEOUT", 0.2)
    host.publish(live(user()))
    assert wait_for(lambda: host.adds)
    threading.Event().wait(0.4)
    host.publish(live(user()))
    settle()
    assert len(host.adds) == 1


def test_pcs_leaving_mid_attempt_tries_again_when_its_back(host, codes, adder):
    host.answer = lambda d: host.publish(AndroidState(False, None, None, Session.RUNNING))
    host.publish(live(user()))
    assert wait_for(lambda: host.adds)
    settle()  # the first answer has run
    host.answer = lambda d: host.publish(SIGNED_IN)
    host.publish(live(user()))
    assert wait_for(lambda: len(host.adds) == 2)
    assert [a.auth_code for a in host.adds] == ["code-1", "code-2"]  # never a code twice


def test_pcs_gone_when_sending_waits_for_it(host, codes, adder):
    host.request_error = Disconnected("PCS isn't connected")
    host.publish(live(user()))
    assert wait_for(lambda: host.sent)
    settle()
    assert len(host.sent) == 1  # no busy loop: the next state brings the next try
    host.request_error = None
    host.answer = lambda d: host.publish(SIGNED_IN)
    host.publish(live(user()))
    assert wait_for(lambda: len(host.sent) == 2)


@pytest.mark.parametrize(
    "error", [TimeoutError("no reply"), UnknownMessage("PCS doesn't understand")]
)
def test_a_send_without_a_reply_still_waits_for_the_result(host, adder, error):
    """The result comes through the state; the reply carries nothing."""
    host.request_error = error
    host.publish(live(user()))
    assert wait_for(lambda: host.sent)
    host.publish(SIGNED_IN)
    settle()
    assert len(host.sent) == 1


# --- auth codes -----------------------------------------------------------------------------


@pytest.mark.parametrize("status", [400, 401, 403, 404])
def test_a_refused_refresh_token_ends_the_attempts(host, codes, adder, caplog, status):
    codes.errors = [RequestError(status, "invalid_grant")]
    with caplog.at_level(logging.ERROR, "recess.host.accounts"):
        host.publish(live(user()))
        assert wait_for(lambda: codes.calls)
        settle()
        host.publish(live(user()))
        settle()
    assert host.sent == [] and len(codes.calls) == 1
    assert "recess login" in caplog.text


@pytest.mark.parametrize(
    "error",
    [
        OSError("Network is unreachable"),
        http.client.RemoteDisconnected("closed"),
        RequestError(500, "backend_error"),
        RequestError(200, "malformed_response", "missing token"),
    ],
    ids=["network", "dropped", "server-error", "no-token"],
)
def test_other_code_errors_are_retried_with_growing_delays(host, codes, adder, error):
    codes.errors = [error, error, error]
    host.publish(live(user()))
    assert wait_for(lambda: host.adds)
    assert len(codes.calls) == 4
    assert adder.slept[:3] == [1, 2, 4]


def test_code_delays_stop_at_an_hour(host, codes, adder):
    codes.errors = [OSError("down")] * 14
    host.publish(live(user()))
    assert wait_for(lambda: host.adds)
    assert adder.slept[:14][-3:] == [2048, 3600, 3600]


# --- stopping -------------------------------------------------------------------------------


def test_stop_ends_a_wait_for_the_result(host, codes):
    made = Adder(host, load_credentials=lambda: Credentials(EMAIL, REFRESH), auth_code=codes)
    thread = threading.Thread(target=made.run, daemon=True)
    thread.start()
    assert wait_for(lambda: host._subscribers)
    host.publish(live(user()))
    assert wait_for(lambda: host.sent)  # now waiting for a result that won't come
    made.stop()
    thread.join(2)
    assert not thread.is_alive()
    assert host._subscribers == []  # unsubscribed on the way out


def test_stop_ends_a_code_retry_wait(host, codes):
    class Waiting(AccountAdder):
        pass  # real sleeps: 1 s, 2 s, …

    codes.errors = [OSError("down")] * 10
    made = Waiting(host, load_credentials=lambda: Credentials(EMAIL, REFRESH), auth_code=codes)
    thread = threading.Thread(target=made.run, daemon=True)
    thread.start()
    assert wait_for(lambda: host._subscribers)
    host.publish(live(user()))
    assert wait_for(lambda: len(codes.calls) == 2, timeout=5)  # in the 2 s wait now
    made.stop()
    thread.join(1)
    assert not thread.is_alive()
