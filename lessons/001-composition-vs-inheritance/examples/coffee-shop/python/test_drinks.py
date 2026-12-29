import unittest

from drinks import Drink, Extra

SHOT = Extra("extra shot", 80)


class DrinkTest(unittest.TestCase):
    def test_plain_drink_costs_its_base_price(self):
        self.assertEqual(Drink("Latte", 400).price_cents(), 400)

    def test_extras_add_to_the_price(self):
        self.assertEqual(Drink("Latte", 400, (Extra("oat milk", 70), SHOT)).price_cents(), 550)

    def test_same_extra_can_be_added_twice(self):
        self.assertEqual(Drink("Latte", 400, (SHOT, SHOT)).price_cents(), 560)
