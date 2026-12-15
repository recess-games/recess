"""PCS's messages: the generated ipc.proto classes against the
known field numbers and against bytes PCS really sent."""

import pytest

from recess.proto.defs.play.games.battlestar.service.v1.proto import ipc_pb2

# The first 28 bytes of a frame PCS sent after connecting (captured on port 50051).
CAPTURED = bytes.fromhex("000000380a065043532d3133b2022d420a0a080a02656e12025553a201021200")


def field(name: str) -> int:
    return ipc_pb2.Datagram.DESCRIPTOR.fields_by_name[name].number


def test_envelope_field_numbers_are_the_known_ones():
    assert field("request_id") == 1
    assert field("response_to") == 2
    assert field("terminal_response") == 4


@pytest.mark.parametrize(
    ("number", "message"),
    [
        (5, "EmptyResponse"),
        (17, "AddAccountRequest"),
        (25, "UnknownMessageResponse"),
        (38, "PlayClientServiceState"),
        (52, "GuestLogEventsRequest"),
        (129, "AndroidUserState"),
        (142, "LaunchGamePcsRequest"),
    ],
)
def test_body_field_numbers_are_the_known_ones(number, message):
    fields = ipc_pb2.Datagram.DESCRIPTOR.fields_by_number
    assert fields[number].message_type.name == message
    # Requests and state go in one oneof, replies in another: one body per datagram.
    oneof = "response_body" if message.endswith("Response") else "request_body"
    assert fields[number].containing_oneof.name == oneof


def test_a_captured_frame_starts_with_a_big_endian_length_then_a_pcs_datagram():
    length = int.from_bytes(CAPTURED[:4], "big")
    assert length == 0x38
    # Only the frame's start was captured: decode the fields it holds completely.
    request_id = CAPTURED[4:12]
    datagram = ipc_pb2.Datagram.FromString(request_id)
    assert datagram.request_id == "PCS-13"
    assert CAPTURED[12:15] == bytes([0xB2, 0x02, 0x2D])  # field 38, length-delimited, 45 bytes


def test_requests_encode_to_known_bytes():
    datagram = ipc_pb2.Datagram(request_id="1")
    datagram.add_account_request.email = "a@b.c"
    datagram.add_account_request.auth_code = "x"
    datagram.add_account_request.user_id.SetInParent()  # user 0
    assert datagram.SerializeToString() == bytes.fromhex(
        "0a0131"  # request_id "1"
        "8a010c"  # field 17, 12 bytes
        "0a056140622e63"  # email
        "120178"  # auth_code
        "1a00"  # user_id: user 0 is an empty AndroidUserId
    )


def test_a_terminal_reply_decodes():
    data = bytes.fromhex("12013120012a00")  # response_to "1", terminal, EmptyResponse
    datagram = ipc_pb2.Datagram.FromString(data)
    assert datagram.response_to == "1"
    assert datagram.terminal_response
    assert datagram.WhichOneof("response_body") == "empty_response"
    assert datagram.WhichOneof("request_body") is None


def test_device_id_is_fixed64_and_reads_in_full():
    state = ipc_pb2.AndroidUserState()
    state.phonesky_readiness_state.device_id = 0xF123456789ABCDEF  # above 2**63: no sign
    data = state.SerializeToString()
    assert data == bytes.fromhex("120919efcdab89674523f1")  # field 3, wire type 1
    decoded = ipc_pb2.AndroidUserState.FromString(data)
    assert str(decoded.phonesky_readiness_state.device_id) == "17375808098319191535"  # decimal
