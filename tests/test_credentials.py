"""Credential store: email from the id_token, and the file on disk."""

import json
import os
import stat
from pathlib import Path

import pytest

from recess.core.credentials import (
    Credentials,
    default_path,
    delete,
    email_from_id_token,
    load,
    save,
)
from recess.core.encoding import b64url


def make_jwt(payload, header=None) -> str:
    """Build an unsigned JWT-shaped string; payload may be a dict or raw bytes."""
    header = header or {"alg": "RS256", "typ": "JWT"}
    raw = payload if isinstance(payload, bytes) else json.dumps(payload).encode()
    return f"{b64url(json.dumps(header).encode())}.{b64url(raw)}.c2lnbmF0dXJl"


def test_reads_email():
    token = make_jwt({"iss": "https://accounts.google.com", "email": "test@example.com"})
    assert email_from_id_token(token) == "test@example.com"


@pytest.mark.parametrize("email", ["a@b.c", "ab@b.c", "abc@b.c"])
def test_all_padding_lengths(email):
    # Payload lengths differ by one byte, so the missing padding is 0, 1 and 2 '='.
    assert email_from_id_token(make_jwt({"email": email})) == email


def test_non_ascii_email():
    assert email_from_id_token(make_jwt({"email": "jösé@example.com"})) == "jösé@example.com"


@pytest.mark.parametrize("token", ["", "abc", "a.b", "a.b.c.d"])
def test_wrong_number_of_parts(token):
    with pytest.raises(ValueError, match="not a JWT"):
        email_from_id_token(token)


def test_payload_not_base64():
    with pytest.raises(ValueError, match="not valid JSON"):
        email_from_id_token("aGVhZA.+++.c2ln")


def test_payload_not_json():
    with pytest.raises(ValueError, match="not valid JSON"):
        email_from_id_token(make_jwt(b"not json"))


def test_payload_not_utf8():
    with pytest.raises(ValueError, match="not valid JSON"):
        email_from_id_token(make_jwt(b"\xff\xfe"))


def test_payload_not_an_object():
    with pytest.raises(ValueError, match="not a JSON object"):
        email_from_id_token(make_jwt(["email", "a@b.c"]))


@pytest.mark.parametrize("payload", [{}, {"email": ""}, {"email": None}, {"email": 42}])
def test_missing_or_bad_email(payload):
    with pytest.raises(ValueError, match="no email"):
        email_from_id_token(make_jwt(payload))


# --- default_path ------------------------------------------------------------


def test_default_path_uses_xdg_config_home(monkeypatch, tmp_path):
    monkeypatch.setenv("XDG_CONFIG_HOME", str(tmp_path))
    assert default_path() == tmp_path / "recess" / "credentials.json"


@pytest.mark.parametrize("value", [None, "", "relative/dir"])
def test_default_path_falls_back_to_dot_config(monkeypatch, tmp_path, value):
    monkeypatch.setenv("HOME", str(tmp_path))
    if value is None:
        monkeypatch.delenv("XDG_CONFIG_HOME", raising=False)
    else:
        monkeypatch.setenv("XDG_CONFIG_HOME", value)
    assert default_path() == tmp_path / ".config" / "recess" / "credentials.json"


# --- save / load / delete ----------------------------------------------------

CREDS = Credentials(email="test@example.com", refresh_token="1//0g-refresh")


def mode(path: Path) -> int:
    return stat.S_IMODE(path.stat().st_mode)


@pytest.fixture
def cred_path(tmp_path):
    return tmp_path / "config" / "recess" / "credentials.json"


def test_round_trip(cred_path):
    save(CREDS, cred_path)
    assert load(cred_path) == CREDS


def test_file_contents(cred_path):
    save(CREDS, cred_path)
    assert json.loads(cred_path.read_text()) == {
        "email": "test@example.com",
        "refresh_token": "1//0g-refresh",
    }


def test_permissions(cred_path):
    save(CREDS, cred_path)
    assert mode(cred_path) == 0o600
    assert mode(cred_path.parent) == 0o700


def test_permissions_ignore_permissive_umask(cred_path):
    old = os.umask(0o000)
    try:
        save(CREDS, cred_path)
    finally:
        os.umask(old)
    assert mode(cred_path) == 0o600


def test_overwrite_replaces_world_readable_file(cred_path):
    cred_path.parent.mkdir(parents=True)
    cred_path.write_text("{}")
    cred_path.chmod(0o644)
    save(CREDS, cred_path)
    assert mode(cred_path) == 0o600
    assert load(cred_path) == CREDS


def test_overwrite_updates_contents(cred_path):
    save(CREDS, cred_path)
    new = Credentials(email="other@example.com", refresh_token="1//new")
    save(new, cred_path)
    assert load(cred_path) == new


def test_no_temp_files_left_behind(cred_path):
    save(CREDS, cred_path)
    save(CREDS, cred_path)
    assert [p.name for p in cred_path.parent.iterdir()] == ["credentials.json"]


def test_temp_file_removed_when_write_fails(cred_path, monkeypatch):
    def boom(*args, **kwargs):
        raise OSError("disk full")

    monkeypatch.setattr("recess.core.files.os.replace", boom)
    with pytest.raises(OSError, match="disk full"):
        save(CREDS, cred_path)
    assert list(cred_path.parent.iterdir()) == []


def test_load_missing_file_is_none(cred_path):
    assert load(cred_path) is None


@pytest.mark.parametrize(
    ("content", "message"),
    [
        ("not json", "not valid JSON"),
        ("[]", "not a JSON object"),
        ('{"email": "a@b.c"}', "refresh_token"),
        ('{"refresh_token": "r"}', "email"),
        ('{"email": "", "refresh_token": "r"}', "email"),
        ('{"email": "a@b.c", "refresh_token": 5}', "refresh_token"),
    ],
)
def test_load_corrupt_file_raises(cred_path, content, message):
    cred_path.parent.mkdir(parents=True)
    cred_path.write_text(content)
    with pytest.raises(ValueError, match=message) as exc:
        load(cred_path)
    assert str(cred_path) in str(exc.value)


def test_load_ignores_extra_fields(cred_path):
    cred_path.parent.mkdir(parents=True)
    cred_path.write_text('{"email": "a@b.c", "refresh_token": "r", "future": 1}')
    assert load(cred_path) == Credentials(email="a@b.c", refresh_token="r")


def test_delete(cred_path):
    save(CREDS, cred_path)
    delete(cred_path)
    assert not cred_path.exists()
    assert load(cred_path) is None


def test_delete_twice_is_fine(cred_path):
    delete(cred_path)
    delete(cred_path)


def test_default_path_used_when_none_given(monkeypatch, tmp_path):
    monkeypatch.setenv("XDG_CONFIG_HOME", str(tmp_path))
    save(CREDS)
    assert load() == CREDS
    assert (tmp_path / "recess" / "credentials.json").exists()
    delete()
    assert load() is None
