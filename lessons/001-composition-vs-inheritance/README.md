# Lesson 1: Composition vs. Inheritance

**Idea:** inheritance says a class *is* a kind of something. Composition says it *has* parts you can swap.
A notification service *has* channels, so new channels plug in without new combination classes.

| Language | Run | Test |
|---|---|---|
| Java 17+ | `cd java && javac -d out src/*.java && java -cp out Main` | `cd java && javac -d out src/*.java test/*.java && java -cp out NotificationTest` |
| Python 3.10+ | `cd python && python3 main.py` | `cd python && python3 -m unittest -v` |
| Go 1.22+ | `cd go && go run .` | `cd go && go test -v ./...` |

The inheritance version is in `java/before/Before.java` (`java java/before/Before.java`).

All three programs must print exactly `expected_output.txt` and pass the cases in `cases.txt`.
Check everything at once from the repo root: `python3 pipeline/run_lesson.py lessons/001-composition-vs-inheritance`

**See it in real life:** [a coffee order, a smart home and an online checkout](examples), in all three languages.

**Try it:** add a `WhatsAppChannel` without editing `NotificationService`.
