"""The items and the sums. Change this when Maya charges in a new way."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Item:
    name: str
    cents: int  # whole cents, so nothing gets rounded by surprise


class Invoice:
    def __init__(self, items: list[Item]) -> None:
        self.items = tuple(items)

    def total(self) -> int:
        return sum(i.cents for i in self.items)
