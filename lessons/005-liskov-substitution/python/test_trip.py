import unittest

from card import Card
from tickets import FlexTicket, Refundable, SaverTicket, Ticket
from trip import Trip


def keeps_its_promise(ticket: Refundable) -> bool:
    """One check for every refundable ticket, including the ones nobody has written yet."""
    card = Card()
    ticket.refund_to(card)
    return card.balance == ticket.price


class GroupTicket(Refundable):
    """A kind of ticket that Trip has never heard of."""

    def terms(self) -> str:
        return "money back if you cancel"

    def refund_to(self, card: Card) -> None:
        card.add(self.price)


class HalfBackTicket(Refundable):
    """It runs, but it only gives half the money back."""

    def terms(self) -> str:
        return "half your money back"

    def refund_to(self, card: Card) -> None:
        card.add(self.price // 2)


def cancel(*tickets: Ticket) -> int:
    card = Card()
    Trip(list(tickets)).cancel(card)
    return card.balance


class TripTest(unittest.TestCase):
    def setUp(self):
        self.grace = FlexTicket("Grace", 6000)
        self.luke = SaverTicket("Luke", 2500)
        self.dev = FlexTicket("Dev", 4000)

    def test_flex_ticket_gives_the_full_price_back(self):
        self.assertTrue(keeps_its_promise(self.grace))

    def test_saver_ticket_is_never_refundable(self):
        self.assertNotIsInstance(self.luke, Refundable)
        self.assertEqual(cancel(self.luke), 0)

    def test_trip_refunds_only_what_was_promised(self):
        self.assertEqual(cancel(self.grace, self.luke, self.dev), 10000)

    def test_order_of_the_tickets_does_not_matter(self):
        self.assertEqual(cancel(self.luke, self.dev, self.grace), 10000)

    def test_trip_refunds_a_ticket_it_has_never_seen(self):
        club = GroupTicket("Club", 4 * 1500)
        self.assertTrue(keeps_its_promise(club))
        self.assertEqual(cancel(self.luke, club), 6000)

    def test_broken_promise_is_caught(self):
        self.assertFalse(keeps_its_promise(HalfBackTicket("Dev", 4000)))

    def test_every_ticket_can_say_its_terms(self):
        self.assertEqual(self.grace.terms(), "money back if you cancel")
        self.assertEqual(self.luke.terms(), "no refunds")


if __name__ == "__main__":
    unittest.main()
