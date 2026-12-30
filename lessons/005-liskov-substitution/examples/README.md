# The same idea in real life

Each folder is a small program in Java, Python and Go. All three print the same output and pass the same tests.

| Example | A stand-in that breaks the promise | A stand-in you can trust |
|---|---|---|
| [`cat-sitter`](cat-sitter) | Joy's brother turns up and says he doesn't do cats | Every `Sitter` leaves a full bowl. A treat on top is fine |
| [`parcel-locker`](parcel-locker) | A letter box that calls itself a locker, and sends the courier home | Every `Locker` takes 10 kilos. Taking more is fine, taking less isn't |
| [`photo-frame`](photo-frame) | A square "frame" that gets taller when you only asked for wider | `SquareFrame` makes its own promise, and both kinds still need glass |

`photo-frame` is the well-known square and rectangle question, with something to hang on the wall.

Run one, from its folder:

- **Java 17+:** `cd java && javac -d out src/*.java && java -cp out Main`
- **Python 3.10+:** `cd python && python3 main.py`
- **Go 1.22+:** `cd go && go run .`

**Try it:** add a fridge locker that takes 10 kilos, but only food. Does it keep the promise that `Courier` counts on?
