# The same idea in real life

Each folder is a small program in Java, Python and Go. All three print the same output and pass the same tests.

| Example | Tied to one thing | Programmed to an interface |
|---|---|---|
| [`photo-uploads`](photo-uploads) | Photos saved on one server's disk, and missing on the other | Saves to any `FileStore`, so a shared bucket fits. This is the "your turn" example in the video |
| [`picnic-planner`](picnic-planner) | A planner that only reads one weather app | Asks any `Forecast` for a chance of rain, even Grandpa's knee |
| [`trip-to-work`](trip-to-work) | A trip plan with bike sums inside it | Asks any `Ride` how many minutes it needs |

Run one, from its folder:

- **Java 17+:** `cd java && javac -d out src/*.java && java -cp out Main`
- **Python 3.10+:** `cd python && python3 main.py`
- **Go 1.22+:** `cd go && go run .`

**Try it:** add a `Taxi` to `trip-to-work` that takes 5 minutes to arrive, then 2 minutes per km. Did `TripToWork` change?
