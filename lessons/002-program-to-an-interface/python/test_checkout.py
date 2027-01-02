import unittest

from checkout import Checkout, PaymentResult
from processors import PennyPayProcessor, SwiftPayProcessor

BOTH = (SwiftPayProcessor(), PennyPayProcessor())


class CheckoutTest(unittest.TestCase):
    def test_both_companies_charge_the_right_price(self):
        for processor in BOTH:
            self.assertEqual(Checkout(processor).buy("Pie", "4242", 905), "Pie: charged $9.05")

    def test_declined_card_is_not_charged(self):
        for processor in BOTH:
            self.assertEqual(Checkout(processor).buy("Pie", "0000", 905), "Pie: card declined")

    def test_penny_pay_is_asked_in_dollars(self):
        self.assertEqual(PennyPayProcessor().pay("4242", 2450).message, "charged $24.50")

    def test_checkout_accepts_a_company_it_has_never_seen(self):
        class AlwaysNo:
            def pay(self, card, cents):
                return PaymentResult(False, "")

        self.assertEqual(Checkout(AlwaysNo()).buy("Pie", "4242", 905), "Pie: card declined")


if __name__ == "__main__":
    unittest.main()
