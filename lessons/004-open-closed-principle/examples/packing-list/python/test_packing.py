import unittest

from packing import Always, Beach, Rain, Suitcase, Trip


class SuitcaseTest(unittest.TestCase):
    def setUp(self):
        self.suitcase = Suitcase([Always(), Rain(), Beach()])

    def test_sunny_day_at_home_needs_only_the_basics(self):
        self.assertEqual(self.suitcase.pack_for(Trip("Home", False)), "keys, phone")

    def test_rain_brings_an_umbrella(self):
        self.assertEqual(self.suitcase.pack_for(Trip("City", True)), "keys, phone, umbrella")

    def test_beach_in_the_rain_packs_for_both(self):
        self.assertEqual(self.suitcase.pack_for(Trip("Beach", True)), "keys, phone, umbrella, towel, sunscreen")
