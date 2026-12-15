"""CLI: login wiring, output streams, exit codes. Never touches Google.

The real loopback listener runs; a thread plays the browser's redirect, and
exchange_code is replaced with a fake.
"""

import base64
import hashlib
import http.client
import json
import logging
import socket
import threading
from urllib.parse import parse_qs, urlsplit

import pytest

import recess.__main__ as cli
from recess.core import credentials, oauth
from recess.core.token_endpoint import TokenError, TokenResponse

EMAIL = "test.user@example.com"


def make_id_token(claims: dict) -> str:
    def part(obj):
        raw = json.dumps(obj).encode()
        return base64.urlsafe_b64encode(raw).rstrip(b"=").decode()

    return f"{part({'alg': 'RS256'})}.{part(claims)}.sig"


class Browser:
    """Plays the browser: sends the redirect for whatever auth URL login builds."""

    def __init__(self, monkeypatch, *, code="4/0Acode", state=None):
        self.code = code
        self.state = state  # None: echo the real state
        self.url = None
        self.port = None
        self.status = None
        self.location = None
        self._thread = None

        real_build = oauth.build_auth_url
        real_wait = oauth.wait_for_code

        def build(session):
            self.url = real_build(session)
            self._send_redirect()
            return self.url

        def wait(server, state, timeout=300):
            return real_wait(server, state, timeout=5)  # never hang a test run

        monkeypatch.setattr(oauth, "build_auth_url", build)
        monkeypatch.setattr(oauth, "wait_for_code", wait)

    def _send_redirect(self):
        assert self.url is not None
        query = parse_qs(urlsplit(self.url).query)
        self.port = urlsplit(query["redirect_uri"][0]).port
        state = self.state if self.state is not None else query["state"][0]

        def run():
            # The listener is already bound, so this waits in its backlog until
            # wait_for_code serves it. http.client never follows the 302.
            conn = http.client.HTTPConnection("127.0.0.1", self.port, timeout=5)
            conn.request("GET", f"/?code={self.code}&state={state}")
            resp = conn.getresponse()
            self.status = resp.status
            self.location = resp.getheader("Location")
            conn.close()

        self._thread = threading.Thread(target=run, daemon=True)
        self._thread.start()

    def join(self):
        if self._thread is not None:
            self._thread.join(timeout=5)


class FakeExchange:
    def __init__(
        self,
        *,
        refresh_token: str | None = "1//0gREFRESH",
        id_token: str | None = None,
        error: Exception | None = None,
    ):
        self.calls = []
        self.refresh_token = refresh_token
        self.id_token = make_id_token({"email": EMAIL}) if id_token is None else id_token
        self.error = error

    def __call__(self, code, redirect_uri, verifier):
        self.calls.append((code, redirect_uri, verifier))
        if self.error is not None:
            raise self.error
        return TokenResponse(
            access_token="ya29.x",
            expires_at=0.0,
            scope="email",
            refresh_token=self.refresh_token,
            id_token=self.id_token or None,
        )


@pytest.fixture(autouse=True)
def config_home(tmp_path, monkeypatch):
    monkeypatch.setenv("XDG_CONFIG_HOME", str(tmp_path))
    return tmp_path


@pytest.fixture
def no_browser_allowed(monkeypatch):
    def refuse(url):
        raise AssertionError("webbrowser.open must not be called")

    monkeypatch.setattr(cli.webbrowser, "open", refuse)


def use_exchange(monkeypatch, fake: FakeExchange) -> FakeExchange:
    monkeypatch.setattr(cli.token_endpoint, "exchange_code", fake)
    return fake


# --- Successful sign-in ----------------------------------------------------------


def test_login_with_browser(monkeypatch, capsys):
    browser = Browser(monkeypatch)
    opened = []
    monkeypatch.setattr(cli.webbrowser, "open", lambda url: opened.append(url) or True)
    use_exchange(monkeypatch, FakeExchange())

    assert cli.main(["login"]) == 0
    browser.join()

    assert opened == [browser.url]
    assert credentials.load() == credentials.Credentials(email=EMAIL, refresh_token="1//0gREFRESH")
    out, err = capsys.readouterr()
    assert out == f"Signed in as {EMAIL}\n"
    assert browser.url not in err  # the browser opened, so no URL to copy
    assert "Waiting for sign-in" in err


def test_exchange_gets_code_redirect_uri_and_verifier(monkeypatch):
    browser = Browser(monkeypatch, code="4/0Aspecific")
    monkeypatch.setattr(cli.webbrowser, "open", lambda url: True)
    exchange = use_exchange(monkeypatch, FakeExchange())

    cli.main(["login"])
    browser.join()

    assert browser.url is not None
    query = parse_qs(urlsplit(browser.url).query)
    ((code, redirect_uri, verifier),) = exchange.calls
    assert code == "4/0Aspecific"
    assert redirect_uri == f"http://localhost:{browser.port}"
    assert redirect_uri == query["redirect_uri"][0]
    assert oauth.pkce_challenge(verifier) == query["code_challenge"][0]


def test_browser_gets_302_to_success_page(monkeypatch):
    browser = Browser(monkeypatch)
    monkeypatch.setattr(cli.webbrowser, "open", lambda url: True)
    use_exchange(monkeypatch, FakeExchange())

    cli.main(["login"])
    browser.join()

    assert browser.status == 302
    assert browser.location == "https://play.google.com/auth/signin/success"


def test_no_browser_prints_url_and_still_waits(monkeypatch, capsys, no_browser_allowed):
    browser = Browser(monkeypatch)
    use_exchange(monkeypatch, FakeExchange())

    assert cli.main(["login", "--no-browser"]) == 0
    browser.join()

    out, err = capsys.readouterr()
    assert browser.url is not None
    assert browser.url in err
    assert browser.url not in out  # stdout carries only the result
    assert out == f"Signed in as {EMAIL}\n"
    assert credentials.load() is not None


def test_browser_failing_to_open_falls_back_to_printing(monkeypatch, capsys):
    browser = Browser(monkeypatch)
    monkeypatch.setattr(cli.webbrowser, "open", lambda url: False)
    use_exchange(monkeypatch, FakeExchange())

    assert cli.main(["login"]) == 0
    browser.join()

    assert browser.url is not None
    assert browser.url in capsys.readouterr().err
    assert credentials.load() is not None


def test_listener_is_closed_after_login(monkeypatch, no_browser_allowed):
    browser = Browser(monkeypatch)
    use_exchange(monkeypatch, FakeExchange())

    cli.main(["login", "--no-browser"])
    browser.join()

    assert browser.port is not None
    with (
        pytest.raises(OSError),
        socket.create_connection(("127.0.0.1", browser.port), timeout=1),
    ):
        pass


def test_login_replaces_existing_credentials(monkeypatch, no_browser_allowed):
    credentials.save(credentials.Credentials(email="old@example.com", refresh_token="old"))
    browser = Browser(monkeypatch)
    use_exchange(monkeypatch, FakeExchange())

    assert cli.main(["login", "--no-browser"]) == 0
    browser.join()

    assert credentials.load() == credentials.Credentials(email=EMAIL, refresh_token="1//0gREFRESH")


# --- Failures --------------------------------------------------------------------


@pytest.mark.parametrize(
    "fake",
    [FakeExchange(refresh_token=None), FakeExchange(id_token="")],
    ids=["no-refresh-token", "no-id-token"],
)
def test_incomplete_token_response_saves_nothing(monkeypatch, capsys, fake, no_browser_allowed):
    browser = Browser(monkeypatch)
    use_exchange(monkeypatch, fake)

    assert cli.main(["login", "--no-browser"]) == 1
    browser.join()

    assert credentials.load() is None
    assert capsys.readouterr().err.splitlines()[-1].startswith("error: ")


def test_state_mismatch_fails_without_exchange(monkeypatch, capsys, no_browser_allowed):
    browser = Browser(monkeypatch, state="forged-state")
    exchange = use_exchange(monkeypatch, FakeExchange())

    assert cli.main(["login", "--no-browser"]) == 1
    browser.join()

    assert exchange.calls == []
    assert credentials.load() is None
    assert browser.status == 400
    assert "error: " in capsys.readouterr().err


def test_token_endpoint_error_is_reported(monkeypatch, capsys, no_browser_allowed):
    browser = Browser(monkeypatch)
    use_exchange(monkeypatch, FakeExchange(error=TokenError(400, "invalid_grant", "Bad Request")))

    assert cli.main(["login", "--no-browser"]) == 1
    browser.join()

    out, err = capsys.readouterr()
    assert out == ""
    assert err.splitlines()[-1] == "error: invalid_grant (HTTP 400): Bad Request"
    assert credentials.load() is None


def test_ctrl_c_exits_130(monkeypatch):
    def interrupt(url):
        raise KeyboardInterrupt

    monkeypatch.setattr(cli.webbrowser, "open", interrupt)
    assert cli.main(["login"]) == 130


def test_secrets_never_printed(monkeypatch, capsys, no_browser_allowed):
    browser = Browser(monkeypatch, code="4/0AsecretCode")
    use_exchange(monkeypatch, FakeExchange(refresh_token="1//0gSECRET"))

    cli.main(["login", "--no-browser"])
    browser.join()

    out, err = capsys.readouterr()
    for secret in ("4/0AsecretCode", "1//0gSECRET", "ya29.x"):
        assert secret not in out
        assert secret not in err


# --- Parser ----------------------------------------------------------------------


def test_no_command_is_a_usage_error(capsys):
    with pytest.raises(SystemExit) as exc:
        cli.main([])
    assert exc.value.code == 2
    assert "COMMAND" in capsys.readouterr().err


def test_no_browser_flag_parses():
    assert cli.build_parser().parse_args(["login", "--no-browser"]).no_browser is True
    assert cli.build_parser().parse_args(["login"]).no_browser is False


@pytest.mark.parametrize(
    ("argv", "level"),
    [
        (["store"], logging.WARNING),
        (["-v", "store"], logging.INFO),
        (["--verbose", "store"], logging.INFO),
        (["-vv", "store"], logging.DEBUG),
        (["-v", "-v", "store"], logging.DEBUG),
        (["-vvv", "store"], logging.DEBUG),
    ],
)
def test_verbose_flag_sets_log_level(argv, level):
    args = cli.build_parser().parse_args(argv)
    assert cli.log_level(args.verbose) == level


# --- whoami ----------------------------------------------------------------------


class FakeRefresh:
    def __init__(self, tokens=("ya29.a0first", "ya29.a0second"), error=None):
        self._tokens = list(tokens)
        self.calls = []
        self.error = error

    def __call__(self, refresh_token):
        self.calls.append(refresh_token)
        if self.error is not None:
            raise self.error
        return TokenResponse(access_token=self._tokens.pop(0), expires_at=1e12, scope="email")


def use_refresh(monkeypatch, fake: FakeRefresh) -> FakeRefresh:
    # TokenProvider binds its default refresh_fn at definition time, so swap the
    # provider the CLI builds rather than token_endpoint.refresh.
    real = cli.TokenProvider
    monkeypatch.setattr(cli, "TokenProvider", lambda creds: real(creds, refresh_fn=fake))
    return fake


def sign_in(email=EMAIL, refresh_token="1//0gSTORED"):
    credentials.save(credentials.Credentials(email=email, refresh_token=refresh_token))


def sha12(token: str) -> str:
    return hashlib.sha256(token.encode()).hexdigest()[:12]


def test_whoami_not_signed_in(capsys):
    assert cli.main(["whoami"]) == 1
    out, err = capsys.readouterr()
    assert out == ""
    assert "Not signed in" in err


def test_whoami_prints_bare_email(capsys):
    sign_in()
    assert cli.main(["whoami"]) == 0
    assert capsys.readouterr().out == f"{EMAIL}\n"


def test_whoami_without_refresh_makes_no_request(monkeypatch):
    sign_in()
    fake = use_refresh(monkeypatch, FakeRefresh())
    cli.main(["whoami"])
    assert fake.calls == []


def test_whoami_refresh_uses_stored_refresh_token(monkeypatch, capsys):
    sign_in(refresh_token="1//0gSTORED")
    fake = use_refresh(monkeypatch, FakeRefresh())

    assert cli.main(["whoami", "--refresh"]) == 0

    assert fake.calls == ["1//0gSTORED"]
    out, err = capsys.readouterr()
    assert out == f"{EMAIL}\n"  # stdout stays script-friendly
    assert sha12("ya29.a0first") in err


def test_whoami_refresh_twice_shows_different_fingerprints(monkeypatch, capsys):
    sign_in()
    use_refresh(monkeypatch, FakeRefresh(tokens=("ya29.a0AAAAAone", "ya29.a0AAAAAtwo")))
    cli.main(["whoami", "--refresh"])
    first = capsys.readouterr().err
    cli.main(["whoami", "--refresh"])
    second = capsys.readouterr().err
    assert sha12("ya29.a0AAAAAone") in first
    assert sha12("ya29.a0AAAAAtwo") in second
    assert first != second


def test_whoami_refresh_never_prints_tokens(monkeypatch, capsys):
    sign_in(refresh_token="1//0gSECRET")
    use_refresh(monkeypatch, FakeRefresh(tokens=("ya29.a0SECRETACCESS",)))
    cli.main(["whoami", "--refresh"])
    out, err = capsys.readouterr()
    for secret in ("1//0gSECRET", "ya29.a0SECRETACCESS", "ya29.a0SECR"):
        assert secret not in out
        assert secret not in err


def test_whoami_refresh_revoked_says_login_again(monkeypatch, capsys):
    sign_in()
    use_refresh(
        monkeypatch,
        FakeRefresh(error=TokenError(400, "invalid_grant", "Token has been revoked.")),
    )
    assert cli.main(["whoami", "--refresh"]) == 1
    out, err = capsys.readouterr()
    assert out == ""
    assert "recess login" in err
    assert credentials.load() is not None  # never deleted automatically


def test_whoami_refresh_other_error(monkeypatch, capsys):
    sign_in()
    use_refresh(monkeypatch, FakeRefresh(error=TokenError(500, "http_error", "boom")))
    assert cli.main(["whoami", "--refresh"]) == 1
    assert capsys.readouterr().err.splitlines()[-1] == "error: http_error (HTTP 500): boom"


def test_whoami_corrupt_credentials(config_home, capsys):
    path = credentials.default_path()
    path.parent.mkdir(parents=True)
    path.write_text("{not json")
    assert cli.main(["whoami"]) == 1
    err = capsys.readouterr().err
    assert err.startswith("error: ")
    assert str(path) in err


# --- logout ----------------------------------------------------------------------


@pytest.fixture
def no_network(monkeypatch):
    def refuse(*args, **kwargs):
        raise AssertionError("logout must not send any request")

    monkeypatch.setattr("recess.core.http.post", refuse)
    monkeypatch.setattr("http.client.HTTPConnection.connect", refuse)


def test_logout_deletes_credentials(capsys, no_network):
    sign_in()
    assert cli.main(["logout"]) == 0
    assert not credentials.default_path().exists()
    assert credentials.load() is None
    assert capsys.readouterr().out == "Signed out\n"


def test_logout_when_not_signed_in_succeeds(capsys, no_network):
    assert cli.main(["logout"]) == 0
    assert capsys.readouterr().out == "Signed out\n"


def test_logout_twice(no_network):
    sign_in()
    assert cli.main(["logout"]) == 0
    assert cli.main(["logout"]) == 0


def test_whoami_after_logout(capsys, no_network):
    sign_in()
    cli.main(["logout"])
    capsys.readouterr()
    assert cli.main(["whoami"]) == 1
    assert "Not signed in" in capsys.readouterr().err


def test_logout_leaves_other_files_alone(no_network):
    sign_in()
    neighbour = credentials.default_path().parent / "other.json"
    neighbour.write_text("{}")
    cli.main(["logout"])
    assert neighbour.exists()
