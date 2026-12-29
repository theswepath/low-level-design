"""The planner asks for a chance of rain. It never asks where the number came from."""
from typing import Protocol


class Forecast(Protocol):
    def rain_chance(self, day: str) -> int: ...


class PhoneApp:
    """Pretend weather app with its numbers built in. A real one would ask a weather service."""
    _chances = {"Saturday": 20, "Sunday": 70}

    def rain_chance(self, day: str) -> int:
        return self._chances.get(day, 50)


class GrandpasKnee:
    """No internet needed. If the knee aches, rain is coming."""

    def __init__(self, aches: bool) -> None:
        self._aches = aches

    def rain_chance(self, day: str) -> int:
        return 90 if self._aches else 10


class PicnicPlanner:
    def __init__(self, forecast: Forecast) -> None:
        self._forecast = forecast

    def plan(self, day: str) -> str:
        chance = self._forecast.rain_chance(day)
        idea = "pack the sandwiches" if chance < 50 else "eat on the sofa"
        return f"{day}: {chance}% chance of rain, {idea}"
