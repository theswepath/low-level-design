"""One class for each offer. Zero cents off means "not for this cart"."""
from typing import Protocol

from cart import Cart


class Discount(Protocol):
    def cents_off(self, cart: Cart) -> int: ...


class BigOrder:
    """Ten percent off when the plants add up to $50 or more."""

    def cents_off(self, cart: Cart) -> int:
        return cart.total() // 10 if cart.total() >= 5000 else 0


class FirstOrder:
    """Five dollars off somebody's first order."""

    def cents_off(self, cart: Cart) -> int:
        return 500 if cart.first_order else 0


class ThirdPlantFree:
    """Buy three plants or more, and the cheapest one is free."""

    def cents_off(self, cart: Cart) -> int:
        return min(cart.prices) if len(cart.prices) >= 3 else 0
