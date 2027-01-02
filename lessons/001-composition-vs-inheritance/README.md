# Lesson 1: Composition vs. Inheritance

**Idea:** inheritance says a class *is* a kind of something. Composition says it *has* parts you can swap.
A shop moves to a new address, and somebody fixes the link in its order emails. Ben gets the new link. Ana, who wants an email and a text, still gets the old one, because her class holds a pasted copy of the email code. We give the notifier a list of channels instead, so each channel's code lives in one place.

| Language | Run | Test |
|---|---|---|
| Java 17+ | `cd java && javac -d out src/*.java && java -cp out Main` | `cd java && javac -d out src/*.java test/*.java && java -cp out NotifierTest` |
| Python 3.10+ | `cd python && python3 main.py` | `cd python && python3 -m unittest -v` |
| Go 1.22+ | `cd go && go run .` | `cd go && go test -v ./...` |

The inheritance version, with its bug, is in `java/before/Before.java` (`java java/before/Before.java`).

All three programs must print exactly `expected_output.txt` and pass the cases in `cases.txt`.
Check everything at once from the repo root: `python3 pipeline/run_lesson.py lessons/001-composition-vs-inheritance`

**See it in real life:** [request checks in an API, an online checkout and a coffee order](examples), in all three languages.

**Try it:** add a `WhatsAppChannel` without editing `Notifier`.

## If an interviewer asks

- **Why prefer composition?** You can change the parts while the program runs, mix them freely, and keep each part's code in one place. With inheritance, every mix needs its own class.
- **How many classes?** With one class for every mix, 3 channels need 7 classes and 4 channels need 15. With composition, 4 channels need 4.
- **Is inheritance wrong, then?** No. Use it when the child really is one of those, and can do everything its parent promises. Lesson 5 is about that test.
- **What does composition cost?** More small classes, and one more step to follow when you read the code. With one channel and no plans for a second, one simple class is better.
