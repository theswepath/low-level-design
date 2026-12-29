# Lesson 2: Program to an Interface

**Idea:** write down what your code *needs*, in its own words, and depend on that. Don't depend on the one company, tool or class that happens to do the job today.
Nina's bakery checkout needs "pay this amount with this card, and tell me if it worked". Any payment company that can keep that promise fits.

| Language | Run | Test |
|---|---|---|
| Java 17+ | `cd java && javac -d out src/*.java && java -cp out Main` | `cd java && javac -d out src/*.java test/*.java && java -cp out CheckoutTest` |
| Python 3.10+ | `cd python && python3 main.py` | `cd python && python3 -m unittest -v` |
| Go 1.22+ | `cd go && go run .` | `cd go && go test -v ./...` |

The version tied to one company is in `java/before/Before.java` (`java java/before/Before.java`).
SwiftPay and PennyPay are made up, and so is the card number that always gets declined.

All three programs must print exactly `expected_output.txt` and pass the cases in `cases.txt`.
Check everything at once from the repo root: `python3 pipeline/run_lesson.py lessons/002-program-to-an-interface`

**See it in real life:** [a picnic plan, a photo backup and a trip to work](examples), in all three languages.

**Try it:** add a `CashProcessor` for people who pay at the counter, without editing `Checkout`.

## If an interviewer asks

- **Does "interface" mean Java's `interface` keyword?** Not only. It means the promise other code relies on. An abstract class can hold one too. Python uses a `Protocol` or plain duck typing, and a Go type fits an interface without saying so.
- **What goes wrong most often?** Copying one company's methods into the interface. If `PaymentProcessor` returned a status of 200, every other company would have to pretend to be SwiftPay.
- **Somebody still writes `new SwiftPayProcessor()`. Isn't that cheating?** One place has to choose. Here it's `Main`, so the choice is made once and the checkout never sees it. Lesson 7, Dependency Injection, looks at that place.
- **Should every class get an interface?** No. With one version and no second in sight, a plain class is easier to read. A stand-in for tests can be a good second version.

## Further reading

Found by searching for how this idea is explained and where people overdo it. The notes above are our own words, not a summary of these pages.

- [Design Principles from Design Patterns](https://www.artima.com/articles/design-principles-from-design-patterns) (Artima)
- [Program to an interface](https://www.baeldung.com/cs/program-to-interface) (Baeldung)
- [Interfaces with a single implementation in Java](https://www.baeldung.com/java-interface-single-implementation) (Baeldung)
- [Good practices: interface overuse](https://dzone.com/articles/good-practices-interface-overuse) (DZone)
