from checkout import Card, Checkout, GiftCard

checkout = Checkout("ana@example.com", Card(2000))
print(checkout.finish(4500))

checkout.pay_with(GiftCard(5000))
print(checkout.finish(4500))
