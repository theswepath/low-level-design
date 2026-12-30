"""The promise: after a visit, the bowl is full. How you do it is up to you."""
from dataclasses import dataclass
from typing import Protocol


@dataclass
class Cat:
    bowl: int = 0  # 100 is full
    treats: int = 0

    def eat(self) -> None:
        self.bowl = 0


class Sitter(Protocol):
    name: str

    def visit(self, cat: Cat) -> None: ...


@dataclass
class Neighbor:
    name: str

    def visit(self, cat: Cat) -> None:
        cat.bowl = 100


@dataclass
class Brother:
    """Keeps the promise, and does a little more. That's fine."""

    name: str

    def visit(self, cat: Cat) -> None:
        cat.bowl = 100
        cat.treats += 1


@dataclass
class Feeder:
    """A machine can stand in too. It tops the bowl up, a scoop at a time."""

    name: str

    def visit(self, cat: Cat) -> None:
        while cat.bowl < 100:
            cat.bowl = min(100, cat.bowl + 30)
