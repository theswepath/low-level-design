from checkout import Checkout
from processors import PennyPayProcessor, SwiftPayProcessor

shop = Checkout(SwiftPayProcessor())
print(shop.buy("Lemon cake", "4242", 2450))

shop = Checkout(PennyPayProcessor())
print(shop.buy("Lemon cake", "4242", 2450))
print(shop.buy("Birthday cake", "0000", 3900))
