# Low-level design plan

70 lessons: 9 foundations, 18 on design patterns, 3 on concurrency, 1 on how to answer the interview, and 27 interview questions in 39 lessons. Java is on screen, with tested code in Java, Python and Go. DSA starts at lesson 071.

## How the topics were chosen
Checked on 29 December 2026.

**Interview questions** were compared across five public lists. 6 are on all five and 7 are on four. These lists are put together by people, some from candidates' reports, so they are a good guide and not a measurement. Say "it's on all five lists we checked", never a percentage.
- A: https://github.com/zhyq014/lld-interview-patterns (Amazon and Uber questions from candidate reports, and a practice bank)
- B: https://github.com/prsnt558908/codezym-low-level-design-solutions
- C: https://www.lowleveldesignmastery.com/blog/low-level-design-interview-questions/
- D: https://www.lldcanvas.in/blog/lld-interview-questions
- E: https://github.com/ashishps1/awesome-low-level-design

**Patterns** use the ratings from https://algo.monster/courses/lld/lld_patterns_overview. https://www.hellointerview.com/learn/low-level-design/in-a-hurry/patterns agrees on Strategy, Observer, State and Factory, but says Singleton and Builder are rare in interviews.

## 1. Foundations
| Lesson | Idea | Example |
|---|---|---|
| 001 | Composition vs. Inheritance | Notification system |
| 002 | Program to an Interface | Payment processor |
| 003 | Single Responsibility | Invoice that calculates, saves and prints |
| 004 | Open/Closed Principle | Discounts in an online shop |
| 005 | Liskov Substitution | Refundable and non-refundable tickets |
| 006 | Interface Segregation | Office printer, scanner and fax |
| 007 | Dependency Injection | Report service with a fake clock |
| 008 | Encapsulation and Valid Objects | Bank account that can't go wrong |
| 009 | Reading a Class Diagram | Library card, book and loan |

## 2. Design patterns
| Lesson | Pattern | Example | How often asked |
|---|---|---|---|
| 010 | Strategy Pattern | Shipping cost calculator | very common |
| 011 | Factory Method | Document exporter | very common |
| 012 | Observer Pattern | Order status updates | very common |
| 013 | State Pattern | Music player | common |
| 014 | Singleton Pattern, and Why to Avoid It | App settings | very common |
| 015 | Decorator Pattern | Gift options on an online order | common |
| 016 | Builder Pattern | Travel booking with many options | common |
| 017 | Adapter Pattern | Old payment system behind a new interface | common |
| 018 | Command Pattern | Smart home remote with undo | common |
| 019 | Composite Pattern | Folders and files | common |
| 020 | Template Method | Import a file: CSV or JSON | occasional |
| 021 | Facade Pattern | One button for movie night | occasional |
| 022 | Proxy Pattern | Slow photo loader with a cache | occasional |
| 023 | Chain of Responsibility | Expense approval | occasional |
| 024 | Abstract Factory | Light and dark app themes | extra |
| 025 | Prototype Pattern | Copying a game level | occasional |
| 026 | Strategy, State or Command? | Choosing the right pattern | extra |
| 027 | Five Patterns Interviewers Rarely Ask | Visitor, Mediator, Memento, Bridge and Flyweight | rare |

## 3. Concurrency
| Lesson | Idea | Example |
|---|---|---|
| 028 | Race Conditions and Locks | Two people buy the last ticket |
| 029 | Producer and Consumer | Restaurant kitchen orders |
| 030 | Avoiding Deadlock | Money transfers between two accounts |

## 4. Answering the interview
| Lesson | Topic | Example |
|---|---|---|
| 031 | How to Answer a Low-Level Design Interview | Movie ticket kiosk, minute by minute |

## 5. Interview questions
| Lesson | Question | This lesson | On how many of the 5 lists |
|---|---|---|---|
| 032 | Parking Lot (part 1 of 2) | spots, tickets and fees | 5 |
| 033 | Parking Lot (part 2 of 2) | two cars, one spot | 5 |
| 034 | Tic-Tac-Toe | the whole design | 3 |
| 035 | Vending Machine | the whole design | 4 |
| 036 | LRU Cache | the whole design | 5 |
| 037 | Elevator System (part 1 of 2) | requests and states | 5 |
| 038 | Elevator System (part 2 of 2) | choosing between several lifts | 5 |
| 039 | Splitwise (part 1 of 2) | splitting a bill | 4 |
| 040 | Splitwise (part 2 of 2) | settling up with fewer payments | 4 |
| 041 | Snake and Ladder | the whole design | 4 |
| 042 | Logging Framework | the whole design | 3 |
| 043 | Library Management System (part 1 of 2) | books, copies and loans | 5 |
| 044 | Library Management System (part 2 of 2) | holds and late fees | 5 |
| 045 | Movie Ticket Booking (part 1 of 2) | shows and seats | 4 |
| 046 | Movie Ticket Booking (part 2 of 2) | holding a seat without double booking | 4 |
| 047 | Rate Limiter (part 1 of 2) | fixed and sliding windows | 3 |
| 048 | Rate Limiter (part 2 of 2) | token bucket and many threads | 3 |
| 049 | Food Delivery (part 1 of 2) | restaurants, carts and orders | 5 |
| 050 | Food Delivery (part 2 of 2) | order states and delivery matching | 5 |
| 051 | Chess Game (part 1 of 2) | board and piece moves | 5 |
| 052 | Chess Game (part 2 of 2) | check, turns and undo | 5 |
| 053 | Publish-Subscribe System (part 1 of 2) | topics and subscribers | 4 |
| 054 | Publish-Subscribe System (part 2 of 2) | slow subscribers and retries | 4 |
| 055 | Car Rental System | the whole design | 4 |
| 056 | ATM | the whole design | 3 |
| 057 | Meeting Room Scheduler | the whole design | 3 |
| 058 | Hotel Booking | the whole design | 3 |
| 059 | Stock Trading System (part 1 of 2) | orders and accounts | 4 |
| 060 | Stock Trading System (part 2 of 2) | matching buyers with sellers | 4 |
| 061 | In-Memory File System (part 1 of 2) | files, folders and paths | 2 |
| 062 | In-Memory File System (part 2 of 2) | search with filters | 2 |
| 063 | Ride-Sharing App (part 1 of 2) | riders, drivers and trips | 2 |
| 064 | Ride-Sharing App (part 2 of 2) | matching and prices | 2 |
| 065 | Text Editor with Undo | the whole design | 2 |
| 066 | Leaderboard | the whole design | 2 |
| 067 | Hit Counter | the whole design | 2 |
| 068 | Online Auction | the whole design | 2 |
| 069 | Task Manager | the whole design | 2 |
| 070 | Pizza Pricing | the whole design | 1 |
