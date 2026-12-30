"""What somebody wants to buy. Money is kept in whole cents, so nothing gets rounded by surprise."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Cart:
    prices: tuple[int, ...]
    first_order: bool = False

    def total(self) -> int:
        return sum(self.prices)
