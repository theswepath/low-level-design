"""An API HAS checks, and asks them in order. The first one that says no decides the answer."""
from dataclasses import dataclass
from typing import Protocol


@dataclass(frozen=True)
class Request:
    user: str  # empty when nobody is logged in
    calls_this_minute: int


class Check(Protocol):
    """Answers with an HTTP status. 200 means "fine, carry on"."""

    def status(self, request: Request) -> int: ...


class LoginCheck:
    def status(self, request: Request) -> int:
        return 200 if request.user else 401


class LimitCheck:
    """Nobody may call more than 100 times a minute."""

    def status(self, request: Request) -> int:
        return 429 if request.calls_this_minute > 100 else 200


class Api:
    def __init__(self, checks: list[Check]) -> None:
        self._checks = tuple(checks)

    def handle(self, request: Request) -> int:
        for check in self._checks:
            status = check.status(request)
            if status != 200:
                return status
        return 200
