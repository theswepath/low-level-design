"""A drink HAS extras. There is no LatteWithOatMilkAndExtraShot class."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Extra:
    name: str
    cents: int


@dataclass(frozen=True)
class Drink:
    name: str
    base_cents: int
    extras: tuple[Extra, ...] = ()

    def price_cents(self) -> int:
        return self.base_cents + sum(extra.cents for extra in self.extras)

    def label(self) -> str:
        added = "".join(f" + {extra.name}" for extra in self.extras)
        return f"{self.name}{added}: ${self.price_cents() // 100}.{self.price_cents() % 100:02}"
