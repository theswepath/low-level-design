from trip import Bike, Bus, TripToWork

trip = TripToWork(6)
print(trip.plan(Bike()))
print(trip.plan(Bus(6)))
