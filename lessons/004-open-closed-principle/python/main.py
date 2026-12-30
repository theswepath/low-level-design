from cart import Cart
from checkout import Checkout
from discounts import BigOrder, FirstOrder, ThirdPlantFree


def dollars(cents: int) -> str:
    return f"${cents // 100}.{cents % 100:02}"


def show(name: str, cart: Cart, checkout: Checkout) -> None:
    print(f"{name}: {dollars(cart.total())}, pays {dollars(checkout.total(cart))}")


theo = Cart((6000, 2000), first_order=True)
ivy = Cart((2000, 2000, 2000))

today = Checkout([BigOrder(), FirstOrder()])
next_week = Checkout([BigOrder(), FirstOrder(), ThirdPlantFree()])

print("With two offers")
show("Theo", theo, today)
show("Ivy", ivy, today)
print("Then Sam adds a third")
show("Theo", theo, next_week)
show("Ivy", ivy, next_week)
