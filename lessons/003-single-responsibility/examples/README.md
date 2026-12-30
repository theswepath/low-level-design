# The same idea in real life

Each folder is a small program in Java, Python and Go. All three print the same output and pass the same tests.

| Example | All in one class | One reason to change each |
|---|---|---|
| [`train-ticket`](train-ticket) | A friendlier time on the screen also changes the code the gate reads | `TicketScreen` is for people, `GateCode` is for the machine |
| [`pancake-recipe`](pancake-recipe) | New pack sizes in the shop mean editing the recipe | `Recipe` knows amounts, `KitchenCard` helps the cook, `ShoppingList` knows packs |
| [`quiz-night`](quiz-night) | A new joke for the room ends up in the spreadsheet | `Score` counts, `QuizHost` talks, `ScoreSheet` fills the columns |

Run one, from its folder:

- **Java 17+:** `cd java && javac -d out src/*.java && java -cp out Main`
- **Python 3.10+:** `cd python && python3 main.py`
- **Go 1.22+:** `cd go && go run .`

**Try it:** the train company wants a platform number on the screen, but not in the gate code. Which classes change?
