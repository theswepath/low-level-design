import unittest

from cart import Cart
from checkout import Checkout
from discounts import BigOrder, FirstOrder, ThirdPlantFree


class CheckoutTest(unittest.TestCase):
    def setUp(self):
        self.two = Checkout([BigOrder(), FirstOrder()])
        self.three = Checkout([BigOrder(), FirstOrder(), ThirdPlantFree()])
        self.theo = Cart((6000, 2000), first_order=True)

    def test_small_order_pays_full_price(self):
        self.assertEqual(self.two.total(Cart((4999,))), 4999)

    def test_big_order_gets_ten_percent_off(self):
        self.assertEqual(self.two.total(Cart((5000,))), 4500)

    def test_first_order_gets_five_dollars_off(self):
        self.assertEqual(self.two.total(Cart((2000,), first_order=True)), 1500)

    def test_third_plant_free_picks_the_cheapest(self):
        self.assertEqual(ThirdPlantFree().cents_off(Cart((3000, 900, 1500))), 900)
        self.assertEqual(ThirdPlantFree().cents_off(Cart((3000, 900))), 0)

    def test_customer_gets_the_best_offer(self):
        flipped = Checkout([FirstOrder(), BigOrder()])  # the order of the list must not matter
        self.assertEqual(self.two.total(self.theo), 7200)
        self.assertEqual(flipped.total(self.theo), 7200)

    def test_new_offer_leaves_old_totals_alone(self):
        self.assertEqual(self.three.total(self.theo), self.two.total(self.theo))

    def test_nobody_pays_less_than_zero(self):
        self.assertEqual(self.two.total(Cart((300,), first_order=True)), 0)


if __name__ == "__main__":
    unittest.main()
