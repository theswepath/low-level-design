# The same idea in real life

Each folder is a small program in Java, Python and Go. All three print the same output and pass the same tests.

| Example | Without composition | With composition |
|---|---|---|
| [`coffee-shop`](coffee-shop) | `LatteWithOatMilkAndExtraShot`, and one more class for every mix | A drink **has** extras, and adds up their prices |
| [`smart-home`](smart-home) | A home class that must be edited for every new gadget | A home **has** devices, and tells each one good night |
| [`online-checkout`](online-checkout) | `CardCheckout`, `GiftCardCheckout`, and so on | A checkout **has** a payment method you can swap when a card is declined |

Run one, from its folder:

- **Java 17+:** `cd java && javac -d out src/*.java && java -cp out Main`
- **Python 3.10+:** `cd python && python3 main.py`
- **Go 1.22+:** `cd go && go run .`

**Try it:** add a robot vacuum to `smart-home` without editing `Home`. How many files did you touch?
