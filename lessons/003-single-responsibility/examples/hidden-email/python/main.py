from customers import CachedCustomer, Customer, CustomerText, SupportScreen

ana = Customer("Ana", "ana@example.com")
cache: dict[str, str] = {}  # stands in for a cache such as Redis; a real one is another server, and entries can expire
cached = CachedCustomer()

print("One class writes both")
shared = CustomerText()
cache["customer:7"] = shared.write(ana)
print("Support screen:", shared.write(ana))
print("Order email goes to:", cached.read(cache["customer:7"]).email)

print("One class each")
cache["customer:7"] = cached.write(ana)
print("Support screen:", SupportScreen().show(ana))
print("Order email goes to:", cached.read(cache["customer:7"]).email)
