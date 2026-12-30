"""The promise: any parcel up to 10 kilos fits. A stand-in may take more, never less."""
from dataclasses import dataclass, field
from typing import Protocol

PROMISED_KILOS = 10


@dataclass(frozen=True)
class Parcel:
    name: str
    kilos: int


class Locker(Protocol):
    name: str

    def store(self, parcel: Parcel) -> bool: ...


@dataclass
class StationLocker:
    name: str

    def store(self, parcel: Parcel) -> bool:
        return parcel.kilos <= PROMISED_KILOS


@dataclass
class GarageLocker:
    """Takes up to 25 kilos. It asks for less from the courier, so it can stand in anywhere."""

    name: str

    def store(self, parcel: Parcel) -> bool:
        return parcel.kilos <= 25


@dataclass
class LetterBox:
    """Only takes 1 kilo. It looks like a small locker, but it can't keep the promise, so it isn't one."""

    name: str

    def post(self, parcel: Parcel) -> bool:
        return parcel.kilos <= 1


@dataclass
class Courier:
    """Goes round the lockers in turn. It trusts the promise, so it never asks which kind it has."""

    log: list[str] = field(default_factory=list)
    carried_home: int = 0

    def deliver(self, parcels: list[Parcel], lockers: list[Locker]) -> None:
        for i, parcel in enumerate(parcels):
            locker = lockers[i % len(lockers)]
            if locker.store(parcel):
                self.log.append(f"{parcel.name}, {parcel.kilos} kg: {locker.name}")
            else:
                self.carried_home += 1
