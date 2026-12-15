"""Loopback listener for the OAuth redirect."""

import socket
import threading

import httpx
import pytest

from recess import constants
from recess.core import oauth
from recess.core.oauth import LoginError, open_listener, wait_for_code

STATE = "expected-state"


class Waiter:
    """Runs wait_for_code in a background thread and keeps its result or exception."""

    def __init__(self, server, state=STATE, timeout=5.0):
        self.result = None
        self.exception = None
        self._thread = threading.Thread(
            target=self._run, args=(server, state, timeout), daemon=True
        )
        self._thread.start()

    def _run(self, server, state, timeout):
        try:
            self.result = wait_for_code(server, state, timeout)
        except Exception as e:  # noqa: BLE001  -- handed back to the test thread
            self.exception = e

    def join(self):
        self._thread.join(timeout=10)
        assert not self._thread.is_alive(), "wait_for_code did not return"
        return self


@pytest.fixture
def server():
    with open_listener() as srv:
        yield srv


def get(server, path):
    # follow_redirects=False: otherwise httpx would go to the real success page.
    return httpx.get(f"http://127.0.0.1:{server.server_port}{path}", follow_redirects=False)


def test_binds_loopback_on_os_chosen_port(server):
    host, port = server.server_address
    assert host == "127.0.0.1"
    assert port != 0


def test_valid_redirect_returns_code_and_302(server):
    waiter = Waiter(server)
    response = get(server, f"/?code=abc&state={STATE}")
    waiter.join()
    assert response.status_code == 302
    assert response.headers["location"] == constants.OAUTH_SUCCESS_URL
    assert waiter.exception is None
    assert waiter.result == "abc"


def test_code_is_url_decoded(server):
    waiter = Waiter(server)
    get(server, f"/?code=4%2F0AbC-d_e&state={STATE}")
    waiter.join()
    assert waiter.result == "4/0AbC-d_e"


def test_extra_query_params_are_ignored(server):
    # Google also sends scope (and sometimes authuser, prompt) on the redirect.
    waiter = Waiter(server)
    get(server, f"/?state={STATE}&code=abc&scope=email+openid&authuser=0")
    waiter.join()
    assert waiter.result == "abc"


def test_wrong_state_is_rejected(server):
    waiter = Waiter(server)
    response = get(server, "/?code=abc&state=wrong")
    waiter.join()
    assert response.status_code == 400
    assert isinstance(waiter.exception, LoginError)
    assert "state" in str(waiter.exception).lower()


def test_missing_state_is_rejected(server):
    waiter = Waiter(server)
    response = get(server, "/?code=abc")
    waiter.join()
    assert response.status_code == 400
    assert isinstance(waiter.exception, LoginError)


def test_google_error_is_reported(server):
    waiter = Waiter(server)
    response = get(server, f"/?error=access_denied&state={STATE}")
    waiter.join()
    assert response.status_code == 200
    assert isinstance(waiter.exception, LoginError)
    assert "access_denied" in str(waiter.exception)


def test_stray_requests_are_ignored(server):
    waiter = Waiter(server)
    favicon = get(server, "/favicon.ico")
    empty = get(server, "/")
    ok = get(server, f"/?code=abc&state={STATE}")
    waiter.join()
    assert favicon.status_code == 404
    assert empty.status_code == 404
    assert ok.status_code == 302
    assert waiter.result == "abc"


def test_times_out_without_a_redirect(server):
    waiter = Waiter(server, timeout=0.2).join()
    assert isinstance(waiter.exception, LoginError)
    assert "timed out" in str(waiter.exception).lower()


def test_an_idle_connection_doesnt_hold_up_the_redirect(server, monkeypatch):
    """Browsers open spare connections and send nothing on them."""
    monkeypatch.setattr(oauth._RedirectHandler, "timeout", 0.1)
    with socket.create_connection(("127.0.0.1", server.server_port)):
        waiter = Waiter(server)
        get(server, f"/?code=abc&state={STATE}")
        assert waiter.join().result == "abc"
