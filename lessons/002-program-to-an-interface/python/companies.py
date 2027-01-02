"""Two made-up payment companies. Pretend we can't change this code. Both decline card 0000."""


class SwiftPay:
    """Counts in cents, and answers with a status, like a web page does."""

    def charge(self, card: str, cents: int) -> dict:
        if card == "0000":
            return {"status": 402, "message": ""}
        return {"status": 200, "message": f"charged ${cents / 100:.2f}"}


class PennyPay:
    """Counts in dollars, and answers yes or no."""

    def charge(self, card: str, dollars: float) -> tuple[bool, str]:
        if card == "0000":
            return False, ""
        return True, f"charged ${dollars:.2f}"
