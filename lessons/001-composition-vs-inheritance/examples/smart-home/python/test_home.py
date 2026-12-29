import unittest

from home import Home, Lamp, Thermostat


class HomeTest(unittest.TestCase):
    def setUp(self):
        self.home = Home()
        self.home.add(Lamp("Lamp"))
        self.home.add(Thermostat(18))

    def test_good_night_reaches_every_device(self):
        self.assertEqual(self.home.good_night(), ["Lamp is off", "Thermostat set to 18 C"])

    def test_empty_room_does_nothing(self):
        self.assertEqual(Home().good_night(), [])

    def test_new_device_joins_the_routine(self):
        class Fan:
            def good_night(self):
                return "Fan is off"

        self.home.add(Fan())
        self.assertEqual(self.home.good_night(), ["Lamp is off", "Thermostat set to 18 C", "Fan is off"])
