"""Credential store: the refresh token and account email, in a file only the user can read."""

import json
from dataclasses import asdict, dataclass
from pathlib import Path

from recess.core import files
from recess.core.encoding import b64url_decode


@dataclass(frozen=True)
class Credentials:
    email: str
    refresh_token: str


def default_path() -> Path:
    """$XDG_CONFIG_HOME/recess/credentials.json, falling back to ~/.config."""
    return files.config_dir() / "credentials.json"


def load(path: Path | None = None) -> Credentials | None:
    """Read stored credentials. None means not signed in (no file).

    Raises ValueError if the file exists but is corrupt.
    """
    path = path or default_path()
    data = files.read_json_object(path, "credentials")
    if data is None:
        return None

    fields = {}
    for name in ("email", "refresh_token"):
        value = data.get(name)
        if not isinstance(value, str) or not value:
            raise ValueError(f"credentials file {path} has no valid {name!r}")
        fields[name] = value
    return Credentials(**fields)


def save(creds: Credentials, path: Path | None = None) -> None:
    """Write credentials atomically, readable only by the user (file 0600, new folder 0700)."""
    files.write_json_atomic(path or default_path(), asdict(creds), mode=0o600)


def delete(path: Path | None = None) -> None:
    """Remove stored credentials."""
    (path or default_path()).unlink(missing_ok=True)


def email_from_id_token(id_token: str) -> str:
    """Read the email claim from an id_token (JWT) without verifying its signature.

    Safe only because the token came straight from Google's token endpoint over TLS.
    Raises ValueError if the token is malformed or has no email.
    """
    parts = id_token.split(".")
    if len(parts) != 3:
        raise ValueError(f"id_token is not a JWT: expected 3 parts, got {len(parts)}")

    try:
        data = json.loads(b64url_decode(parts[1]))
    except ValueError as e:  # bad base64, bad UTF-8, or bad JSON
        raise ValueError(f"id_token payload is not valid JSON: {e}") from e

    if not isinstance(data, dict):
        raise ValueError("id_token payload is not a JSON object")  # noqa: TRY004

    email = data.get("email")
    if not isinstance(email, str) or not email:
        raise ValueError("id_token has no email claim")
    return email
