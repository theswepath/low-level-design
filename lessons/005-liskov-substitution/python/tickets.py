"""Each kind of ticket promises only what it can really do."""
from abc import ABC, abstractmethod
from dataclasses import dataclass

from card import Card


@dataclass(frozen=True)
class Ticket(ABC):
    """Only what every ticket can really promise."""

    rider: str
    price: int

    @abstractmethod
    def terms(self) -> str: ...


class Refundable(Ticket):
    """A ticket that promises one thing more."""

    @abstractmethod
    def refund_to(self, card: Card) -> None:
        """The full price goes back on the card."""


class FlexTicket(Refundable):
    """Costs more, and you get your money back if you cancel."""

    def terms(self) -> str:
        return "money back if you cancel"

    def refund_to(self, card: Card) -> None:
        card.add(self.price)


class SaverTicket(Ticket):
    """Cheap, and honest about it: it never says it can be refunded."""

    def terms(self) -> str:
        return "no refunds"
