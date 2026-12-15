"""The resolution a game runs at, in physical pixels. Android scales it to the window."""

from dataclasses import dataclass


@dataclass(frozen=True, order=True)
class Size:
    width: int
    height: int

    def __str__(self) -> str:
        return f"{self.width}x{self.height}"


@dataclass(frozen=True)
class DisplaySettings:
    """What a launch asks for: the size to run at, and the sizes on offer."""

    size: Size
    available: tuple[Size, ...]


def native(size: Size) -> DisplaySettings:
    """Exactly this size, the only one on offer."""
    return DisplaySettings(size, (size,))
