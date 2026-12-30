# The same idea in real life

Each folder is a small program in Java, Python and Go. All three print the same output and pass the same tests.

| Example | One long `if` chain | Open to new things, closed to edits |
|---|---|---|
| [`packing-list`](packing-list) | A beach trip means editing the code that packs for rain | Each `Reason` to pack brings its own things, and the suitcase just asks them all |
| [`password-check`](password-check) | Each new rule goes in the middle of the old ones | Each `Rule` explains itself, and the sign-up form shows what they say |
| [`step-badges`](step-badges) | A new badge can hide one that people already earned | Each `Badge` decides for itself, and the walk collects them |

Run one, from its folder:

- **Java 17+:** `cd java && javac -d out src/*.java && java -cp out Main`
- **Python 3.10+:** `cd python && python3 main.py`
- **Go 1.22+:** `cd go && go run .`

**Try it:** the family is taking the dog. Which files in `packing-list` do you need to open?
