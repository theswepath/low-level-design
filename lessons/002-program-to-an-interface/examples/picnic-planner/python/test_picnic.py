import unittest

from picnic import PhoneApp, PicnicPlanner


class PicnicTest(unittest.TestCase):
    def test_dry_day_means_picnic(self):
        self.assertEqual(PicnicPlanner(PhoneApp()).plan("Saturday"),
                         "Saturday: 20% chance of rain, pack the sandwiches")

    def test_wet_day_means_stay_in(self):
        self.assertEqual(PicnicPlanner(PhoneApp()).plan("Sunday"),
                         "Sunday: 70% chance of rain, eat on the sofa")

    def test_planner_trusts_any_forecast(self):
        class Desert:
            def rain_chance(self, day):
                return 0

        self.assertEqual(PicnicPlanner(Desert()).plan("Friday"),
                         "Friday: 0% chance of rain, pack the sandwiches")
