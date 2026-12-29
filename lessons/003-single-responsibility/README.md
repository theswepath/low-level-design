# Lesson 3: Single Responsibility

**Idea:** keep code together when it changes for the same reason, and apart when it changes for different ones. A quick way to find the reasons is to ask *who* would want the change.
Maya's customers want a nicer page. Leo, who does her books, needs a file his program can read. When one class serves them both, a change for one can break the other.

| Language | Run | Test |
|---|---|---|
| Java 17+ | `cd java && javac -d out src/*.java && java -cp out Main` | `cd java && javac -d out src/*.java test/*.java && java -cp out InvoiceTest` |
| Python 3.10+ | `cd python && python3 main.py` | `cd python && python3 -m unittest -v` |
| Go 1.22+ | `cd go && go run .` | `cd go && go test -v ./...` |

The class that does all three jobs is in `java/before/Before.java` (`java java/before/Before.java`). It prints a tidy invoice, then can't load the file it saved.
To keep the lesson small, "the file" is the text that would go in it. No real file is written.

All three programs must print exactly `expected_output.txt` and pass the cases in `cases.txt`.
Check everything at once from the repo root: `python3 pipeline/run_lesson.py lessons/003-single-responsibility`

**See it in real life:** [a train ticket, a pancake recipe and a quiz night](examples), in all three languages.

**Try it:** Maya wants to text people "Your bike's ready: $63.50". Add that without opening `InvoicePrinter` or `InvoiceFile`.

## If an interviewer asks

- **Does it mean a class should do only one thing?** That's the usual short version, and it's easy to take too far. "One reason to change" is closer. `InvoiceFile` both writes and reads, and that's right: if the format changes, both change together.
- **The printer and the file have nearly the same loop. Isn't that repeated code?** The lines look alike today, but they answer to different people. Sharing them is what broke Maya's files. Share code when it has to change together, not only because it looks the same.
- **How do you spot a class with too many jobs?** Ask "what would make me open this file?" If the answers come from different people, that's a clue. So is a change to one feature that breaks another.
- **Can you overdo it?** Yes. A class for every method spreads one idea over many files. If a single class does the job and stays tidy, leave it alone.
- **Who puts the pieces together?** Here it's `Main`. In a bigger program it's often a small service class that calls the others in order.

## Further reading

Found by searching for how this idea is explained, asked about and overdone. The notes above are our own words, not a summary of these pages.

- [The Single Responsibility Principle](https://blog.cleancoder.com/uncle-bob/2014/05/08/SingleReponsibilityPrinciple.html) (Robert C. Martin): the reasons to change come from people
- [Design principles for low-level design interviews](https://www.hellointerview.com/learn/low-level-design/in-a-hurry/design-principles) (Hello Interview): use the idea, and explain the trade-off, instead of reciting names
- [The Single Responsibility Principle revisited](https://thevaluable.dev/single-responsibility-principle-revisited/) (The Valuable Dev): what happens when you split too much
- [Single Responsibility Principle](https://algo.monster/courses/lld/lld_srp) (AlgoMonster): what would make you open this file?
