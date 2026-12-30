# Lesson 4: Open/Closed Principle

**Idea:** when one kind of change keeps coming back, arrange the code so that change means adding something new, not editing what already works. "Open" to new things, "closed" to edits.
Rosa sells houseplants online, and her son Sam has a new offer every week. When every offer lives in one `if` chain, his five-dollar gift makes a customer pay three dollars more. When every offer is its own class, a new one can't get in the way of the old ones.

| Language | Run | Test |
|---|---|---|
| Java 17+ | `cd java && javac -d out src/*.java && java -cp out Main` | `cd java && javac -d out src/*.java test/*.java && java -cp out CheckoutTest` |
| Python 3.10+ | `cd python && python3 main.py` | `cd python && python3 -m unittest -v` |
| Go 1.22+ | `cd go && go run .` | `cd go && go test -v ./...` |

The version with the `if` chain is in `java/before/Before.java` (`java java/before/Before.java`). It shows the same cart costing 7200 cents before Sam's gift, and 7500 after it.

All three programs must print exactly `expected_output.txt` and pass the cases in `cases.txt`.
Check everything at once from the repo root: `python3 pipeline/run_lesson.py lessons/004-open-closed-principle`

**See it in real life:** [a packing list, a password check and step badges](examples), in all three languages.

**Try it:** Sam wants a dollar off for every plant in the cart. Add that without opening `Checkout`.

## If an interviewer asks

- **You still edit `Main` to add the new offer. Isn't that cheating?** Something has to say which offers are on. The point is to keep that choice in one plain list, away from the code that does the sums. Adding a line there can't change how `BigOrder` works.
- **Closed to every change?** No, that isn't possible. `Checkout` is closed to new *offers*. If Rosa decided that offers should add up, instead of taking the best one, you'd open `Checkout`, and that's fine. You choose the change you expect.
- **What about bugs?** Open the class and fix it. The idea is about new features, not about leaving mistakes alone.
- **Could you just reorder the `if`s?** With these two offers, yes. But every new offer brings the question back, and nothing in the code tells you which order is right.
- **When is it too much?** With one offer and no second in sight, an `if` is easier to read. Build the plug-in point when the same kind of change turns up again.
- **Is this the Strategy pattern?** The shape is very close: an interface with several versions behind it. Open/closed is the goal, and Strategy is one way to get there. It has its own lesson later.

## Further reading

Found by searching for how this idea is explained, asked about and overdone. The notes above are our own words, not a summary of these pages.

- [The Open Closed Principle](https://blog.cleancoder.com/uncle-bob/2014/05/12/TheOpenClosedPrinciple.html) (Robert C. Martin): plug-ins as the picture to keep in mind
- [Design principles for low-level design interviews](https://www.hellointerview.com/learn/low-level-design/in-a-hurry/design-principles) (Hello Interview): comes up often, and is easy to overdo
- [Patterns in Practice: The Open Closed Principle](https://learn.microsoft.com/en-us/archive/msdn-magazine/2008/june/patterns-in-practice-the-open-closed-principle) (Jeremy Miller): a direction to lean in, not a finish line
- [Open-Closed Principle: The Hard Parts](https://dev.to/mayallo/open-closed-principle-the-hard-parts-501c) (Mohamed Mayallo): bug fixes are an exception, and guessing the next change is the hard bit
- [The Open-Closed Principle, in review](https://codeblog.jonskeet.uk/2013/03/15/the-open-closed-principle-in-review/) (Jon Skeet): a careful argument that the name is confusing
