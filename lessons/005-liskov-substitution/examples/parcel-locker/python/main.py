from lockers import Courier, GarageLocker, Parcel, StationLocker

courier = Courier()
courier.deliver(
    [Parcel("Books", 9), Parcel("Lamp", 3), Parcel("Boots", 2)],
    [StationLocker("station locker"), GarageLocker("garage locker")],
)
print("\n".join(courier.log))
print(f"Carried home: {courier.carried_home}")
