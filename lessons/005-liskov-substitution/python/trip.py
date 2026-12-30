"""Some tickets, bought together. Cancelling refunds each ticket that promised a refund."""
from card import Card
from tickets import Refundable, Ticket


class Trip:
    def __init__(self, tickets: list[Ticket]) -> None:
        self._tickets = tuple(tickets)

    def cancel(self, card: Card) -> None:
        for ticket in self._tickets:
            if isinstance(ticket, Refundable):
                ticket.refund_to(card)
