"""One class for each company. Each keeps the PaymentProcessor promise in its own way."""
from checkout import PaymentResult
from companies import PennyPay, SwiftPay


class SwiftPayProcessor:
    def __init__(self) -> None:
        self._company = SwiftPay()

    def pay(self, card: str, cents: int) -> PaymentResult:
        reply = self._company.charge(card, cents)
        return PaymentResult(reply["status"] == 200, reply["message"])


class PennyPayProcessor:
    def __init__(self) -> None:
        self._company = PennyPay()

    def pay(self, card: str, cents: int) -> PaymentResult:
        ok, message = self._company.charge(card, cents / 100)
        return PaymentResult(ok, message)
