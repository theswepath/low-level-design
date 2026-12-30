from sitters import Brother, Cat, Feeder, Neighbor

sitters = [Neighbor("Joy"), Brother("Andre"), Feeder("Feeder")]
for day, sitter in zip(["Monday", "Tuesday", "Wednesday"], sitters):
    cat = Cat()
    sitter.visit(cat)
    print(f"{day}: {sitter.name} came, bowl at {cat.bowl}, treats {cat.treats}")
