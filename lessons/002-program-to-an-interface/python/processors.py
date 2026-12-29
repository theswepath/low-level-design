"""One class per company. Each keeps the PaymentProcessor promise in its own way."""
from checkout import PaymentResult
from companies import PennyPay, SwiftPay


class SwiftPayProcessor:
    def __init__(self) -> None:
        self._swift = SwiftPay()

    def pay(self, card: str, cents: int) -> PaymentResult:
        reply = self._swift.charge(card, cents, "USD")
        return PaymentResult(reply["status"] == 200, reply["charge_id"])


class PennyPayProcessor:
    def __init__(self) -> None:
        self._penny = PennyPay()

    def pay(self, card: str, cents: int) -> PaymentResult:
        ok, reference = self._penny.send(card, dollars(cents))
        return PaymentResult(ok, reference)


def dollars(cents: int) -> str:
    """2450 cents becomes "24.50". Whole numbers all the way, so no rounding surprises."""
    return f"{cents // 100}.{cents % 100:02}"
