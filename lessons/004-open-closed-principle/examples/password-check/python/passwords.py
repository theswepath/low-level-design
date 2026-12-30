"""Each rule says what to fix, or gives back an empty text when all is well."""
from typing import Protocol


class Rule(Protocol):
    def fix(self, password: str) -> str: ...


class LongEnough:
    def fix(self, password: str) -> str:
        return "make it 8 or longer" if len(password) < 8 else ""


class HasNumber:
    def fix(self, password: str) -> str:
        return "" if any(c in "0123456789" for c in password) else "add a number"


class NoSpaces:
    def fix(self, password: str) -> str:
        return "leave out the spaces" if " " in password else ""


class SignUpForm:
    """Shows what the rules say. A new rule never changes this class."""

    def __init__(self, rules: list[Rule]) -> None:
        self._rules = tuple(rules)

    def check(self, password: str) -> str:
        fixes = [r.fix(password) for r in self._rules]
        return "; ".join(f for f in fixes if f) or "looks good"
