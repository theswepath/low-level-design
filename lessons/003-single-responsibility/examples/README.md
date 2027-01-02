# The same idea in real life

Each folder is a small program in Java, Python and Go. All three print the same output and pass the same tests.

| Example | All in one class | One reason to change each |
|---|---|---|
| [`hidden-email`](hidden-email) | Hiding an email on the support screen also hides it in the cache, so order emails go to `a***@example.com` | `SupportScreen` hides the email, and `CachedCustomer` keeps it. This is the "your turn" example in the video |
| [`pancake-recipe`](pancake-recipe) | New pack sizes in the shop mean editing the recipe | `Recipe` knows amounts, `KitchenCard` helps the cook, `ShoppingList` knows packs |
| [`quiz-night`](quiz-night) | A new joke for the room ends up in the spreadsheet | `Score` counts, `QuizHost` talks, `ScoreSheet` fills the columns |

Run one, from its folder:

- **Java 17+:** `cd java && javac -d out src/*.java && java -cp out Main`
- **Python 3.10+:** `cd python && python3 main.py`
- **Go 1.22+:** `cd go && go run .`

**Try it:** the support team wants to see only the first letter of the name as well. Which class changes?
