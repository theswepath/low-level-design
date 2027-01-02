# Lesson 3: Single Responsibility

**Idea:** a class should have one reason to change. To find the reasons, ask *who* would want each change.
Maya tunes and repairs pianos. Her customers want a comma in the big prices on paper. A report loads the saved files every morning, and it can't read a comma. Both prices came from one shared method, so a change for the paper stopped a $1,250 invoice loading. We split the class in three: the sums, the page and the file.

| Language | Run | Test |
|---|---|---|
| Java 17+ | `cd java && javac -d out src/*.java && java -cp out Main` | `cd java && javac -d out src/*.java test/*.java && java -cp out InvoiceTest` |
| Python 3.10+ | `cd python && python3 main.py` | `cd python && python3 -m unittest -v` |
| Go 1.22+ | `cd go && go run .` | `cd go && go test -v ./...` |

The version with the bug is in `java/before/Before.java` (`java java/before/Before.java`).
To keep the lesson small, "the file" is the text that would go in it. No real file is written.

All three programs must print exactly `expected_output.txt` and pass the cases in `cases.txt`.
Check everything at once from the repo root: `python3 pipeline/run_lesson.py lessons/003-single-responsibility`

**See it in real life:** [a hidden email, a pancake recipe and a quiz night](examples), in all three languages.

**Try it:** Maya wants to text people "Your piano's ready: $95.00". Add that without opening `InvoicePrinter` or `InvoiceFile`.

## If an interviewer asks

- **Does it mean a class should do only one thing?** That's the short version, and it's easy to take too far. `InvoiceFile` writes and reads, and that's right: if the format changes, both change together.
- **What counts as a reason to change?** People explain it in two ways. Robert C. Martin ties it to the person or team asking. Others look at the kind of change. Pick one, say which, and use it on the example. Here both give the same three classes.
- **The printer and the file have nearly the same loop. Isn't that repeated code?** The lines look alike today, but they change for different people. Sharing the price method is what broke the file. Share code when it has to change together, not only because it looks the same.
- **Is a bug fix a reason to change?** Not in this sense. Fixing a mistake is the programmer's job, whoever the class serves.
- **How do you spot a class with too many jobs?** Somebody changes one feature, and a different one breaks. Needing the word "and" to describe a class is another hint.
- **Can you overdo it?** Yes. A class for every method spreads one idea over many files. If a small class only ever changes for one reason, leave it alone.
- **How would a test have caught this?** Save an invoice over $999.99 and load it back, as `big_invoice_loads_back_the_same` does. Small prices never get a comma, so a test with $95 passes.

## Further reading

Found by searching for how this idea is explained, asked about and overdone. The notes above are our own words, not a summary of these pages.

- [The Single Responsibility Principle](https://blog.cleancoder.com/uncle-bob/2014/05/08/SingleReponsibilityPrinciple.html) (Robert C. Martin): the reasons to change come from people
- [Notes on the Clean Architecture chapter](https://rob-richardson.gitbook.io/software-engineering/clean-architecture/part-3-design-principles/7-single-responsibility-principle) (Rob Richardson): what goes wrong when two teams share one calculation
- [Single Responsibility Principle](https://algomaster.io/learn/lld/srp) (AlgoMaster): common follow-up questions, and splitting too much
- [Single Responsibility Principle in Java](https://www.baeldung.com/java-single-responsibility-principle) (Baeldung): keeping code that belongs together in one class
