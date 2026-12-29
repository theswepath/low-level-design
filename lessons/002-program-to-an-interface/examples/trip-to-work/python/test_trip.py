import unittest

from trip import Bike, Bus, TripToWork


class TripTest(unittest.TestCase):
    def test_bike_time_depends_on_distance(self):
        self.assertEqual(TripToWork(3).plan(Bike()), "Leave 12 minutes before work")

    def test_bus_adds_the_wait(self):
        self.assertEqual(TripToWork(3).plan(Bus(10)), "Leave 16 minutes before work")

    def test_trip_works_with_any_ride(self):
        class Teleporter:
            def minutes_for(self, km):
                return 0

        self.assertEqual(TripToWork(3).plan(Teleporter()), "Leave 0 minutes before work")
