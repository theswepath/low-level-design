"""Each badge decides for itself whether a walk earns it."""
from dataclasses import dataclass
from typing import Protocol


@dataclass(frozen=True)
class Walk:
    steps: int
    start_hour: int


class Badge(Protocol):
    name: str

    def earned_by(self, walk: Walk) -> bool: ...


class TenThousand:
    name = "Ten Thousand"

    def earned_by(self, walk: Walk) -> bool:
        return walk.steps >= 10_000


class EarlyBird:
    name = "Early Bird"

    def earned_by(self, walk: Walk) -> bool:
        return walk.start_hour < 7


class BadgeBoard:
    """Collects what a walk earned. A new badge can't hide an old one."""

    def __init__(self, badges: list[Badge]) -> None:
        self._badges = tuple(badges)

    def earned_by(self, walk: Walk) -> str:
        return " + ".join(b.name for b in self._badges if b.earned_by(walk)) or "no badges yet"
