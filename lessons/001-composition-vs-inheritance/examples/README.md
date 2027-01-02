# The same idea in real life

Each folder is a small program in Java, Python and Go. All three print the same output and pass the same tests.

| Example | Without composition | With composition |
|---|---|---|
| [`api-checks`](api-checks) | `LoginApi`, `LimitApi`, `LoginAndLimitApi`, and so on | An API **has** checks, and asks them one by one. This is the "your turn" example in the video |
| [`online-checkout`](online-checkout) | `CardCheckout`, `GiftCardCheckout`, and so on | A checkout **has** a payment method you can swap when a card is declined |
| [`coffee-shop`](coffee-shop) | `LatteWithOatMilkAndExtraShot`, and one more class for every mix | A drink **has** extras, and adds up their prices |

Run one, from its folder:

- **Java 17+:** `cd java && javac -d out src/*.java && java -cp out Main`
- **Python 3.10+:** `cd python && python3 main.py`
- **Go 1.22+:** `cd go && go run .`

**Try it:** the shop is closed for repairs. Add a check to `api-checks` that answers 503 for everybody, without editing `Api`.
