"""Each reason brings its own things. The suitcase asks them all."""
from dataclasses import dataclass
from typing import Protocol


@dataclass(frozen=True)
class Trip:
    place: str
    rain: bool


class Reason(Protocol):
    def pack(self, trip: Trip) -> list[str]: ...


class Always:
    def pack(self, trip: Trip) -> list[str]:
        return ["keys", "phone"]


class Rain:
    def pack(self, trip: Trip) -> list[str]:
        return ["umbrella"] if trip.rain else []


class Beach:
    def pack(self, trip: Trip) -> list[str]:
        return ["towel", "sunscreen"] if trip.place == "Beach" else []


class Suitcase:
    """Never needs to know what the reasons are."""

    def __init__(self, reasons: list[Reason]) -> None:
        self._reasons = tuple(reasons)

    def pack_for(self, trip: Trip) -> str:
        return ", ".join(thing for r in self._reasons for thing in r.pack(trip))
