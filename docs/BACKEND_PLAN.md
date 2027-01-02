# Backend Basics plan

18 lessons (032 to 049), between the design lessons and the interview questions. Java is on screen, with tested code in Java, Python and Go.

Why it's here: viewers want to become backend engineers, and backend roadmaps and interview guides put APIs, databases, caching and queues at the center. Examples: [TechScreen's interview guide](https://techscreen.app/articles/backend-engineer-interview-guide-2026) and [Vibe Engines' roadmap](https://vibeengines.com/roadmap/backend-engineer). These are opinions, not hiring data, so never turn them into a percentage.

The programs use no outside libraries. A small in-memory stand-in plays the database, cache or queue, so that the tests are repeatable. Say so in the video, and say what a real one adds.

| Lesson | Idea | What goes wrong |
|---|---|---|
| 032 | What Happens When You Call an API | One request, from button to database |
| 033 | Designing a REST API | Orders in an online shop |
| 034 | Status Codes and Error Messages | A failed payment that says 200 OK |
| 035 | Idempotency: Safe Retries | One tap, two charges |
| 036 | Pagination | A page with a million orders |
| 037 | Logging In: Sessions and Tokens | Staying logged in on two devices |
| 038 | Designing Database Tables | Customers, orders and products |
| 039 | Database Indexes | An order search that takes 9 seconds |
| 040 | Transactions | Money leaves one account and never arrives |
| 041 | Isolation Levels | Two people see the last item in stock |
| 042 | The N+1 Query Problem | A page that runs 101 queries |
| 043 | SQL or NoSQL? | Choosing storage for a shopping cart |
| 044 | Caching | A product page that reads the same row all day |
| 045 | When a Cache Goes Wrong | An old price, and a thundering herd |
| 046 | Message Queues | Sending a receipt without slowing the checkout |
| 047 | Retries and Dead Letter Queues | One bad message that blocks the rest |
| 048 | Timeouts and Circuit Breakers | A slow payment company takes the shop down |
| 049 | Logs, Metrics and Traces | Finding one slow request among thousands |
