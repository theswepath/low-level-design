"""The card the trip was paid with. It counts what has come back, in whole cents."""


class Card:
    def __init__(self) -> None:
        self.balance = 0

    def add(self, cents: int) -> None:
        self.balance += cents
