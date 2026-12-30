from packing import Always, Beach, Rain, Suitcase, Trip

suitcase = Suitcase([Always(), Rain(), Beach()])
print("City, rain:", suitcase.pack_for(Trip("City", rain=True)))
print("Beach, sun:", suitcase.pack_for(Trip("Beach", rain=False)))
