"""Gets the code that signs the account in on Android."""

from recess import constants
from recess.core.encoding import json_compact
from recess.core.http import RequestError, post


def android_auth_code(
    refresh_token: str, device_id: str, url: str = constants.TOKEN_BOOTSTRAP_URL
) -> str:
    data = post(
        url,
        bootstrap_body(refresh_token, device_id).encode("utf-8"),
        "application/json; charset=utf-8",
    )

    token = data.get("token")

    if token is None:
        raise RequestError(200, "malformed_response", "missing token")

    if token == "":
        raise RequestError(200, "malformed_response", "empty token")

    if not isinstance(token, str):
        raise RequestError(200, "malformed_response", f"token not a string: {token}")

    return token


def bootstrap_body(refresh_token: str, device_id: str) -> str:
    return json_compact(
        [
            ("refresh_token", refresh_token),
            ("device_type", "windows"),
            ("device_id", device_id),
            ("client_id", constants.ANDROID_CLIENT_ID),
        ]
    )
