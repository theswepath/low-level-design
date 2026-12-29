"""A checkout HAS a payment method. CardCheckout and GiftCardCheckout are never needed."""
from typing import Protocol


class PaymentMethod(Protocol):
    name: str

    def pay(self, cents: int) -> bool: ...


class Card:
    """Pretend card: approves up to a limit. A real one would call a payment provider."""
    name = "Card"

    def __init__(self, limit_cents: int) -> None:
        self._limit = limit_cents

    def pay(self, cents: int) -> bool:
        return cents <= self._limit


class GiftCard:
    name = "gift card"

    def __init__(self, balance_cents: int) -> None:
        self._balance = balance_cents

    def pay(self, cents: int) -> bool:
        if cents > self._balance:
            return False
        self._balance -= cents
        return True


class Checkout:
    def __init__(self, email: str, method: PaymentMethod) -> None:
        self._email = email
        self._method = method

    def pay_with(self, method: PaymentMethod) -> None:
        self._method = method

    def finish(self, cents: int) -> str:
        if not self._method.pay(cents):
            return f"{self._method.name} declined"
        return f"Paid ${cents // 100}.{cents % 100:02} with {self._method.name}, receipt sent to {self._email}"
