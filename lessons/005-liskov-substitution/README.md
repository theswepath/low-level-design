# Lesson 5: Liskov Substitution

**Idea:** if one type can stand in for another, it has to keep the same promise. Code that works with the first one should work with the second, with no surprises.
Grace cancels a train trip for three. She's owed $100, and she gets $60 and an error. Every ticket promises a refund, and Luke's cheap ticket can't give one. We move the refund into its own small promise, `Refundable`, so that only the tickets that can keep it make it.

| Language | Run | Test |
|---|---|---|
| Java 17+ | `cd java && javac -d out src/*.java && java -cp out Main` | `cd java && javac -d out src/*.java test/*.java && java -cp out TripTest` |
| Python 3.10+ | `cd python && python3 main.py` | `cd python && python3 -m unittest -v` |
| Go 1.22+ | `cd go && go run .` | `cd go && go test -v ./...` |

The version that crashes is in `java/before/Before.java` (`java java/before/Before.java`). It shows 6000 cents back on the card where 10000 were owed.

All three programs must print exactly `expected_output.txt` and pass the cases in `cases.txt`.
Check everything at once from the repo root: `python3 pipeline/run_lesson.py lessons/005-liskov-substitution`

**See it in real life:** [a cat sitter, a parcel locker and a photo frame](examples), in all three languages.

**Try it:** Dev finds a ticket that gives half the money back. Is it `Refundable`? Read the promise in `Refundable`, then run your ticket through `keepsItsPromise` in the tests.

## If an interviewer asks

- **Give me an example that breaks it.** A method that throws "not supported" is the easiest one to spot. A square that extends a rectangle is the classic one: set the width, and the height changes too. It's in [`photo-frame`](examples/photo-frame).
- **It compiles. Isn't that enough?** No. The compiler checks that the method is there. It can't check that the method does what was promised. That's what `keepsItsPromise` is for.
- **What may a stand-in change?** It may ask for less and give more. It may not ask for more or give less. [`parcel-locker`](examples/parcel-locker) shows the first half, and [`cat-sitter`](examples/cat-sitter) the second.
- **Isn't `instanceof Refundable` the same bad check?** `instanceof SaverTicket` asks which class it is, so every new kind of ticket means another check. `instanceof Refundable` asks what the ticket can do, so new kinds need no change here. If you'd like no check at all, keep a separate `List<Refundable>` from the moment the tickets are bought.
- **Could the saver ticket just return zero?** It depends on the promise. For "how much would I get back?", zero is an honest answer, and one type is simpler. For "the full price goes back on the card", doing nothing is a broken promise that nobody notices.
- **Doesn't Java break this itself?** People do argue about it. `List.of(1, 2).add(3)` throws `UnsupportedOperationException`. The documentation of `Collection` marks `add` as optional, so the written promise allows it, but it still surprises people.
- **Is it only about inheritance?** No. It holds for interfaces too, and for Go, which has no `extends`. Anything that can be passed in somebody's place makes their promise.

## Further reading

Pages that turned up when we searched for how this idea is asked about and argued over. The notes above are our own words, not a summary of these pages.

- [Liskov substitution principle](https://en.wikipedia.org/wiki/Liskov_substitution_principle) (Wikipedia)
- [Java Collections API Design FAQ](https://cs-214.epfl.ch/jdk-21.0.9-docs/api/java.base/java/util/doc-files/coll-designfaq.html) (JDK documentation)
- [Liskov Substitution Principle in Java](https://www.baeldung.com/java-liskov-substitution-principle) (Baeldung)
- [The Liskov Substitution Principle does more than you think](https://buttondown.com/hillelwayne/archive/the-liskov-substitution-principle-does-more-than) (Hillel Wayne)
- [Give an example of a violation](https://viacheslavchernyshov.github.io/java-interview-questions-and-answers/questions/18-oop-and-solid/06-give-an-example-of-liskov-substitution-principle-violation/) (a list of Java interview questions)
