import unittest

from checkout import Checkout, PaymentResult
from processors import PennyPayProcessor, SwiftPayProcessor, dollars


class CheckoutTest(unittest.TestCase):
    def test_same_checkout_works_with_both_companies(self):
        self.assertEqual(Checkout(SwiftPayProcessor()).buy("Pie", "4242", 900), "Pie: paid, receipt swift-1")
        self.assertEqual(Checkout(PennyPayProcessor()).buy("Pie", "4242", 900), "Pie: paid, receipt penny-1")

    def test_declined_card_is_not_paid(self):
        for processor in (SwiftPayProcessor(), PennyPayProcessor()):
            self.assertEqual(Checkout(processor).buy("Pie", "0000", 900), "Pie: card declined")

    def test_penny_pay_gets_dollars_as_text(self):
        self.assertEqual([dollars(2450), dollars(905)], ["24.50", "9.05"])

    def test_checkout_accepts_a_company_it_has_never_seen(self):
        class AlwaysNo:
            def pay(self, card, cents):
                return PaymentResult(False, "")

        self.assertEqual(Checkout(AlwaysNo()).buy("Pie", "4242", 900), "Pie: card declined")


if __name__ == "__main__":
    unittest.main()
