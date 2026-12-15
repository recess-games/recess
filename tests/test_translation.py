"""Whether Android runs ARM code, from its properties."""

import pytest

from recess.android.translation import arm_translation


@pytest.mark.parametrize(
    ("bridge", "abilist", "expected"),
    [
        # Live on Waydroid with libndk_translation (AMD).
        ("libndk_translation.so", "x86_64,arm64-v8a,x86", True),
        # libhoudini (Intel).
        ("libhoudini.so", "x86_64,x86,arm64-v8a,armeabi-v7a,armeabi", True),
        # A bridge set, ABIs not (yet) listed for it.
        ("libhoudini.so", "x86_64,x86", True),
        # 32-bit ARM only.
        ("0", "x86_64,x86,armeabi-v7a", True),
        # Stock x86 Waydroid image.
        ("0", "x86_64,x86", False),
        ("", "x86_64,x86", False),
        # ARM Android (an ARM host).
        ("", "arm64-v8a,armeabi-v7a,armeabi", True),
        # Properties not loaded yet.
        ("", "", None),
        ("libndk_translation.so", " ", None),
    ],
)
def test_arm_translation(bridge, abilist, expected):
    assert arm_translation(bridge, abilist) is expected


def test_getprops_trailing_newline_is_ignored():
    assert arm_translation("0\n", "x86_64,x86\n") is False
