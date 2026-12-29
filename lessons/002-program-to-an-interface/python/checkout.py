"""The checkout knows one promise, PaymentProcessor. It never names a payment company."""
from dataclasses import dataclass
from typing import Protocol


@dataclass(frozen=True)
class PaymentResult:
    approved: bool
    receipt: str


class PaymentProcessor(Protocol):
    def pay(self, card: str, cents: int) -> PaymentResult: ...


class Checkout:
    def __init__(self, processor: PaymentProcessor) -> None:
        self._processor = processor

    def buy(self, item: str, card: str, cents: int) -> str:
        result = self._processor.pay(card, cents)
        if not result.approved:
            return f"{item}: card declined"
        return f"{item}: paid, receipt {result.receipt}"
