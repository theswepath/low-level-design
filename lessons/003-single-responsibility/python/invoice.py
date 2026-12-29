"""What was done, and what it adds up to. Nothing about paper, nothing about files."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Item:
    name: str
    cents: int


class Invoice:
    def __init__(self, items: list[Item]) -> None:
        self.items = tuple(items)

    def total(self) -> int:
        return sum(item.cents for item in self.items)
