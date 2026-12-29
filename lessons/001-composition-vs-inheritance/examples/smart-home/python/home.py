"""A home HAS devices. It is not a kind of lamp, and it never asks what each device is."""
from dataclasses import dataclass
from typing import Protocol


class Device(Protocol):
    def good_night(self) -> str: ...


@dataclass
class Lamp:
    name: str

    def good_night(self) -> str:
        return f"{self.name} is off"


@dataclass
class Thermostat:
    night_celsius: int

    def good_night(self) -> str:
        return f"Thermostat set to {self.night_celsius} C"


@dataclass
class DoorLock:
    door: str

    def good_night(self) -> str:
        return f"{self.door} is locked"


class Home:
    def __init__(self) -> None:
        self._devices: list[Device] = []

    def add(self, device: Device) -> None:
        self._devices.append(device)

    def good_night(self) -> list[str]:
        return [device.good_night() for device in self._devices]
