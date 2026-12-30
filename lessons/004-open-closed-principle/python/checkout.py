"""The shop's rule: each customer gets the one offer that saves them the most."""
from cart import Cart
from discounts import Discount


class Checkout:
    def __init__(self, discounts: list[Discount]) -> None:
        self._discounts = tuple(discounts)

    def total(self, cart: Cart) -> int:
        off = max((d.cents_off(cart) for d in self._discounts), default=0)
        return max(0, cart.total() - off)
