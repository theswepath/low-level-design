from checkout import Checkout
from processors import PennyPayProcessor, SwiftPayProcessor

print("Through SwiftPay")
shop = Checkout(SwiftPayProcessor())
print(shop.buy("Lemon cake", "4242", 2450))

print("After the swap to PennyPay")
shop = Checkout(PennyPayProcessor())
print(shop.buy("Lemon cake", "4242", 2450))
print(shop.buy("Birthday cake", "0000", 3900))
