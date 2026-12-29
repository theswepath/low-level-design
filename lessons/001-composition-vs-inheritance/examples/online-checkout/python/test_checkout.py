import unittest

from checkout import Card, Checkout, GiftCard

PAID = "Paid $5.00 with Card, receipt sent to a@example.com"


class CheckoutTest(unittest.TestCase):
    def test_pays_with_the_chosen_method(self):
        self.assertEqual(Checkout("a@example.com", Card(1000)).finish(500), PAID)

    def test_failed_payment_sends_no_receipt(self):
        self.assertEqual(Checkout("a@example.com", GiftCard(100)).finish(500), "gift card declined")

    def test_method_can_change_before_paying(self):
        checkout = Checkout("a@example.com", GiftCard(100))
        checkout.pay_with(Card(1000))
        self.assertEqual(checkout.finish(500), PAID)
