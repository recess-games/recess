"""The JSPB codec: protobufs as JSON arrays, field N at index N-1.

Uses the shipped bridge messages. The bridge schemas have no bytes or floating-point fields, so
those types are checked with the well-known wrapper messages, where the value is field 1.
"""

import json
import logging
import math

import pytest
from google.protobuf import wrappers_pb2

from recess.proto import from_jspb, to_jspb
from recess.proto.defs.play.games.battlestar.client.v1.proto import (
    desktop_pb2,
    local_state_pb2,
    web_pb2,
)

INSTANCE = "abc-123"


def compact(value) -> str:
    return json.dumps(value, separators=(",", ":"))


def sample_game() -> local_state_pb2.LocalGame:
    game = local_state_pb2.LocalGame()
    game.game_id.android_package_name = "com.example.game"
    game.lifecycle.state = local_state_pb2.Lifecycle.INSTALLED
    game.platform = local_state_pb2.LocalGame.PLATFORM_ANDROID
    game.installed_timestamp_ms = 1765400000000
    game.installation_size_bytes = 2**60
    game.capabilities.SetInParent()
    return game


def sample_local_state() -> local_state_pb2.LocalState:
    state = local_state_pb2.LocalState()
    state.local_game.add().CopyFrom(sample_game())
    state.instance_info.instances.add(
        email="me@example.com", is_foreground=True, instance_id=INSTANCE
    )
    return state


def sample_library() -> local_state_pb2.LibraryState:
    library = local_state_pb2.LibraryState(state_version=1)
    library.libraries[INSTANCE].local_games.add().CopyFrom(sample_game())
    library.libraries[INSTANCE].state_version = 1
    return library


GAME_JSPB = '[["com.example.game"],[4],null,null,1765400000000,1,"1152921504606846976",[]]'


# --- Encoding --------------------------------------------------------------------


def test_empty_message_is_empty_array():
    assert to_jspb(local_state_pb2.LocalState()) == []


def test_field_n_at_index_n_minus_1_with_no_trailing_nulls():
    req = desktop_pb2.InstallGameRequest(package_name="com.x", game_install_referrer="ref")
    assert to_jspb(req) == ["com.x", None, None, None, None, "ref"]


def test_proto3_defaults_are_not_encoded():
    req = desktop_pb2.InstallGameRequest(package_name="com.x", attempt_free_purchase=False)
    assert to_jspb(req) == ["com.x"]


def test_explicit_optional_default_is_encoded():
    req = desktop_pb2.InstallGameRequest(install_volume_id="")
    assert to_jspb(req) == [None] * 10 + [""]


def test_local_state_matches_expected_array():
    expected = f'[[{GAME_JSPB}],null,null,null,null,null,null,[[["me@example.com",null,true,null,"{INSTANCE}"]]]]'
    assert compact(to_jspb(sample_local_state())) == expected


def test_map_with_message_values_is_list_of_pairs():
    assert compact(to_jspb(sample_library())) == f'[[["{INSTANCE}",[[{GAME_JSPB}],1]]],1]'


def test_map_with_scalar_values():
    req = web_pb2.OpenPostGameSurveyRequest(product_metadata={"a": "1"})
    assert to_jspb(req) == [None, None, None, [["a", "1"]]]


def test_repeated_scalars():
    info = local_state_pb2.LocalExperimentInfo(static_flag=["x", "y"])
    assert to_jspb(info) == [None, ["x", "y"]]


def test_enum_is_its_number():
    req = desktop_pb2.InstallGameRequest(
        package_type=desktop_pb2.InstallGameRequest.PACKAGE_TYPE_PC_PMI
    )
    assert to_jspb(req) == [None] * 13 + [4]


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        (2**53 - 1, 2**53 - 1),
        (2**53, str(2**53)),
        (-(2**53 - 1), -(2**53 - 1)),
        (-(2**53), str(-(2**53))),
    ],
)
def test_int64_is_a_number_only_while_exact_in_js(value, expected):
    req = desktop_pb2.InstallGameRequest(wpk_version_code=value)
    assert to_jspb(req)[11] == expected


def test_empty_oneof_member_is_set_as_empty_array():
    req = desktop_pb2.DesktopRequest()
    req.complete_onboarding_request.SetInParent()
    assert compact(to_jspb(req)) == "[null,null,null,null,null,null,null,[]]"


def test_bytes_are_standard_base64():
    assert to_jspb(wrappers_pb2.BytesValue(value=b"\xfb\xff")) == ["+/8="]


# --- Decoding --------------------------------------------------------------------


@pytest.mark.parametrize(
    "msg",
    [
        sample_local_state(),
        sample_library(),
        web_pb2.OpenPostGameSurveyRequest(
            package_name="p", session_duration_seconds=2**62, product_metadata={"a": "1"}
        ),
        local_state_pb2.LocalExperimentInfo(dynasty_enabled=True, static_flag=["x", "y"]),
        wrappers_pb2.BytesValue(value=bytes(range(256))),
        wrappers_pb2.DoubleValue(value=0.1),
    ],
    ids=lambda m: m.DESCRIPTOR.name,
)
def test_round_trip(msg):
    assert from_jspb(to_jspb(msg), type(msg)) == msg


def test_round_trip_through_json_text():
    state = sample_local_state()
    assert from_jspb(json.loads(compact(to_jspb(state))), local_state_pb2.LocalState) == state


def test_empty_array_is_empty_message():
    assert from_jspb([], local_state_pb2.LocalState) == local_state_pb2.LocalState()


def test_nulls_are_unset():
    req = from_jspb(["com.x", None, None, None, None, None], desktop_pb2.InstallGameRequest)
    assert req == desktop_pb2.InstallGameRequest(package_name="com.x")


def test_empty_array_marks_oneof_member_set():
    req = from_jspb([None] * 7 + [[]], desktop_pb2.DesktopRequest)
    assert req.WhichOneof("request") == "complete_onboarding_request"


@pytest.mark.parametrize(
    ("field", "name"),
    [(1, "install_game_request"), (2, "launch_game_request"), (36, "prepare_purchase_request")],
)
def test_desktop_request_identified_by_set_field(field, name):
    req = from_jspb([None] * (field - 1) + [["com.x"]], desktop_pb2.DesktopRequest)
    assert req.WhichOneof("request") == name


def test_web_request_identified_by_set_field():
    state = sample_local_state()
    push = web_pb2.WebRequest()
    push.update_local_state_request.local_state.CopyFrom(state)
    decoded = from_jspb(to_jspb(push), web_pb2.WebRequest)
    assert decoded.WhichOneof("request") == "update_local_state_request"
    assert decoded.update_local_state_request.local_state == state


# --- Trailing {"N": value} object ------------------------------------------------


def test_trailing_object_holds_fields_by_number():
    req = from_jspb(["com.x", {"14": 1}], desktop_pb2.InstallGameRequest)
    assert req.package_name == "com.x"
    assert req.package_type == desktop_pb2.InstallGameRequest.PACKAGE_TYPE_ANDROID


def test_trailing_object_is_not_a_positional_field():
    # Without splitting it off, the object would land in field 4 (download_url).
    req = from_jspb(["com.x", None, None, {"6": "ref"}], desktop_pb2.InstallGameRequest)
    assert req == desktop_pb2.InstallGameRequest(package_name="com.x", game_install_referrer="ref")


def test_trailing_object_alone():
    req = from_jspb([{"1": "com.x", "12": "5"}], desktop_pb2.InstallGameRequest)
    assert req == desktop_pb2.InstallGameRequest(package_name="com.x", wpk_version_code=5)


def test_trailing_object_in_nested_message():
    state = from_jspb([None, None, None, [{"1": True}]], local_state_pb2.LocalState)
    assert state.local_experiment_info.dynasty_enabled is True


def test_last_field_kept_when_there_is_no_trailing_object():
    req = from_jspb(["com.x", None, None, None, None, "ref"], desktop_pb2.InstallGameRequest)
    assert req.game_install_referrer == "ref"


# --- Unknown fields --------------------------------------------------------------


def test_unknown_positional_field_is_skipped_and_logged(caplog):
    with caplog.at_level(logging.DEBUG, logger="recess.proto"):
        req = from_jspb(["https://x", None, 7], web_pb2.OpenDeepLinkRequest)
    assert req == web_pb2.OpenDeepLinkRequest(deep_link_url="https://x")
    assert "3" in caplog.text


def test_unknown_field_in_trailing_object_is_skipped():
    req = from_jspb(["https://x", {"99": "new"}], web_pb2.OpenDeepLinkRequest)
    assert req == web_pb2.OpenDeepLinkRequest(deep_link_url="https://x")


def test_reserved_field_number_is_skipped():
    # Field 9 of InstallGameRequest is reserved: an older page might still send it.
    req = from_jspb([None] * 8 + ["old"], desktop_pb2.InstallGameRequest)
    assert req == desktop_pb2.InstallGameRequest()


# --- Lenient scalars -------------------------------------------------------------


@pytest.mark.parametrize("value", [5, "5"])
def test_int64_accepts_number_or_string(value):
    req = from_jspb([None] * 11 + [value], desktop_pb2.InstallGameRequest)
    assert req.wpk_version_code == 5


def test_int64_beyond_2_53_from_string_is_exact():
    req = from_jspb([None] * 11 + ["9007199254740993"], desktop_pb2.InstallGameRequest)
    assert req.wpk_version_code == 2**53 + 1


@pytest.mark.parametrize(
    ("value", "expected"), [(True, True), (False, False), (1, True), (0, False)]
)
def test_bool_accepts_bool_or_0_1(value, expected):
    req = from_jspb([None, value], desktop_pb2.InstallGameRequest)
    assert req.attempt_free_purchase is expected


def test_enum_accepts_number():
    req = from_jspb([None] * 13 + [2], desktop_pb2.InstallGameRequest)
    assert req.package_type == desktop_pb2.InstallGameRequest.PACKAGE_TYPE_PC_LEGACY


def test_enum_accepts_unknown_number():
    # proto3 enums are open: a value newer than our schema is kept, not rejected.
    req = from_jspb([None] * 13 + [99], desktop_pb2.InstallGameRequest)
    assert req.package_type == 99


@pytest.mark.parametrize(
    ("text", "expected"),
    [("+/8=", b"\xfb\xff"), ("+/8", b"\xfb\xff"), ("-_8", b"\xfb\xff"), ("", b"")],
    ids=["padded", "unpadded", "urlsafe", "empty"],
)
def test_bytes_accept_padded_unpadded_and_urlsafe(text, expected):
    assert from_jspb([text], wrappers_pb2.BytesValue).value == expected


@pytest.mark.parametrize(
    ("value", "check"),
    [
        (1, lambda v: v == 1.0),
        (0.5, lambda v: v == 0.5),
        ("NaN", math.isnan),
        ("Infinity", lambda v: v == math.inf),
        ("-Infinity", lambda v: v == -math.inf),
    ],
)
def test_double_accepts_numbers_and_special_strings(value, check):
    assert check(from_jspb([value], wrappers_pb2.DoubleValue).value)


# --- Malformed input -------------------------------------------------------------


@pytest.mark.parametrize(
    "data",
    [
        [None, "yes"],  # bool field
        [None, 2],  # bool field
        [5],  # string field
        [None] * 11 + ["five"],  # int64 field
        [None] * 11 + [True],  # int64 field
        [None] * 6 + ["not a message"],  # message field
        [None] * 13 + [1.5],  # enum field
    ],
)
def test_wrong_value_type_raises_value_error(data):
    with pytest.raises(ValueError, match="InstallGameRequest"):
        from_jspb(data, desktop_pb2.InstallGameRequest)


def test_repeated_field_must_be_array():
    with pytest.raises(ValueError, match="static_flag"):
        from_jspb([None, "x"], local_state_pb2.LocalExperimentInfo)


def test_repeated_message_element_must_be_array():
    with pytest.raises(ValueError, match="local_game"):
        from_jspb([["not a message"]], local_state_pb2.LocalState)


@pytest.mark.parametrize("pairs", [[["only-key"]], [["k", "v", "extra"]], ["k"], "k"])
def test_map_entries_must_be_pairs(pairs):
    with pytest.raises(ValueError, match="product_metadata"):
        from_jspb([None, None, None, pairs], web_pb2.OpenPostGameSurveyRequest)


@pytest.mark.parametrize("data", [5, None, "[]", {"1": "x"}, True], ids=repr)
def test_top_level_value_must_be_array(data):
    with pytest.raises(ValueError, match="InstallGameRequest: expected a JSPB array"):
        from_jspb(data, desktop_pb2.InstallGameRequest)
