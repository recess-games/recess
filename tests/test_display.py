"""The resolution a game runs at."""

from recess.core.display import DisplaySettings, Size, native


def test_sizes_print_as_wxh():
    assert str(Size(2520, 1080)) == "2520x1080"


def test_native_is_exactly_the_monitor():
    """No rounding, no ratio, no tier cap."""
    assert native(Size(3440, 1440)) == DisplaySettings(Size(3440, 1440), (Size(3440, 1440),))
