"""One recipe, two readers: the cook at the stove and whoever goes to the shop."""


class Recipe:
    """Knows the amounts. Change it when the pancakes taste wrong."""

    def __init__(self, people: int) -> None:
        self.eggs = people
        self.flour_grams = people * 125


class KitchenCard:
    """For the cook. Change it when the instructions are confusing."""

    def text(self, r: Recipe) -> str:
        return f"Whisk {r.eggs} eggs into {r.flour_grams} g of flour"


class ShoppingList:
    """For the shop, which sells eggs in sixes and flour by the kilo. Change it when the packs change."""

    def text(self, r: Recipe) -> str:
        boxes = _count(_packs(r.eggs, 6), "box", "boxes")
        bags = _count(_packs(r.flour_grams, 1000), "bag", "bags")
        return f"Buy: {boxes} of 6 eggs, {bags} of flour"


def _packs(need: int, size: int) -> int:
    return (need + size - 1) // size


def _count(n: int, one: str, many: str) -> str:
    return f"{n} {one if n == 1 else many}"
