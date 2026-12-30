import unittest

from lockers import PROMISED_KILOS, Courier, GarageLocker, Parcel, StationLocker

STATION, GARAGE = StationLocker("station"), GarageLocker("garage")
HEAVIEST = Parcel("Promised", PROMISED_KILOS)


class LockerTest(unittest.TestCase):
    def test_every_locker_takes_ten_kilos(self):
        for locker in (STATION, GARAGE):
            self.assertTrue(locker.store(HEAVIEST))

    def test_taking_more_is_fine(self):
        self.assertFalse(STATION.store(Parcel("Bike", 20)))
        self.assertTrue(GARAGE.store(Parcel("Bike", 20)))

    def test_courier_never_carries_a_parcel_home(self):
        courier = Courier()
        courier.deliver([HEAVIEST] * 3, [STATION, GARAGE])
        self.assertEqual((len(courier.log), courier.carried_home), (3, 0))


if __name__ == "__main__":
    unittest.main()
