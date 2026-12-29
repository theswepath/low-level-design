"""The trip needs one number from a ride. Pedals or an engine? Not its problem."""
from typing import Protocol


class Ride(Protocol):
    def minutes_for(self, km: int) -> int: ...


class Bike:
    def minutes_for(self, km: int) -> int:
        return km * 4


class Bus:
    """The bus is faster, but first you wait for it."""

    def __init__(self, wait_minutes: int) -> None:
        self._wait = wait_minutes

    def minutes_for(self, km: int) -> int:
        return self._wait + km * 2


class TripToWork:
    def __init__(self, km: int) -> None:
        self._km = km

    def plan(self, ride: Ride) -> str:
        return f"Leave {ride.minutes_for(self._km)} minutes before work"
