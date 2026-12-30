"""All that every frame can promise: how big it is, and how much glass it needs."""
from dataclasses import dataclass
from typing import Protocol


class Shape(Protocol):
    @property
    def width(self) -> int: ...

    @property
    def height(self) -> int: ...


def glass(shape: Shape) -> int:
    return shape.width * shape.height


@dataclass(frozen=True)
class Frame:
    """The promise: a new width leaves the height alone."""

    width: int
    height: int

    def with_width(self, width: int) -> "Frame":
        return Frame(width, self.height)


@dataclass(frozen=True)
class SquareFrame:
    """In maths a square is a rectangle. Here it can't keep Frame's promise, so it makes its own."""

    side: int

    @property
    def width(self) -> int:
        return self.side

    @property
    def height(self) -> int:
        return self.side

    def with_side(self, side: int) -> "SquareFrame":
        return SquareFrame(side)
