"""Two made-up payment companies. Pretend we can't change this code. Both decline card 0000."""


class SwiftPay:
    def __init__(self) -> None:
        self._charges = 0

    def charge(self, card: str, cents: int, currency: str) -> dict:
        if card == "0000":
            return {"status": 402, "charge_id": ""}
        self._charges += 1
        return {"status": 200, "charge_id": f"swift-{self._charges}"}


class PennyPay:
    def __init__(self) -> None:
        self._payments = 0

    def send(self, card: str, dollars: str) -> tuple[bool, str]:
        if card == "0000":
            return False, ""
        self._payments += 1
        return True, f"penny-{self._payments}"
