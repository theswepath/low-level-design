from home import DoorLock, Home, Lamp, Thermostat

home = Home()
home.add(Lamp("Bedroom lamp"))
home.add(Thermostat(18))
print(*home.good_night(), sep="\n")

print("--- after buying a door lock ---")
home.add(DoorLock("Front door"))
print(*home.good_night(), sep="\n")
