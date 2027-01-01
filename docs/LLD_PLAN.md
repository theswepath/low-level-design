# Low-level design plan

70 lessons: 9 foundations, 18 on design patterns, 3 on concurrency, 1 on how to answer the interview, and 27 interview questions in 39 lessons. Java is on screen, with tested code in Java, Python and Go. Lessons 032 to 049 are the [Backend Basics](BACKEND_PLAN.md), and DSA starts at lesson 089.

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
| 006 | Interface Segregation | File storage service: read, write and share links |
| 007 | Dependency Injection | Report service with a fake clock |
| 008 | Encapsulation and Valid Objects | Bank account that can't go wrong |
| 009 | Reading a Class Diagram | Library card, book and loan |

## 2. Design patterns
| Lesson | Pattern | Example | How often asked |
|---|---|---|---|
| 010 | Strategy Pattern | Shipping cost calculator | very common |
| 011 | Factory Method | Document exporter | very common |
| 012 | Observer Pattern | Order status updates | very common |
| 013 | State Pattern | Order status: paid, packed, shipped | common |
| 014 | Singleton Pattern, and Why to Avoid It | App settings | very common |
| 015 | Decorator Pattern | Gift options on an online order | common |
| 016 | Builder Pattern | Travel booking with many options | common |
| 017 | Adapter Pattern | Old payment system behind a new interface | common |
| 018 | Command Pattern | Smart home remote with undo | common |
| 019 | Composite Pattern | Folders and files | common |
| 020 | Template Method | Import a file: CSV or JSON | occasional |
| 021 | Facade Pattern | One checkout call for payment, stock and email | occasional |
| 022 | Proxy Pattern | Slow photo loader with a cache | occasional |
| 023 | Chain of Responsibility | Expense approval | occasional |
| 024 | Abstract Factory | Switching between two cloud providers | extra |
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
| 050 | Parking Lot (part 1 of 2) | spots, tickets and fees | 5 |
| 051 | Parking Lot (part 2 of 2) | two cars, one spot | 5 |
| 052 | Tic-Tac-Toe | the whole design | 3 |
| 053 | Vending Machine | the whole design | 4 |
| 054 | LRU Cache | the whole design | 5 |
| 055 | Elevator System (part 1 of 2) | requests and states | 5 |
| 056 | Elevator System (part 2 of 2) | choosing between several lifts | 5 |
| 057 | Splitwise (part 1 of 2) | splitting a bill | 4 |
| 058 | Splitwise (part 2 of 2) | settling up with fewer payments | 4 |
| 059 | Snake and Ladder | the whole design | 4 |
| 060 | Logging Framework | the whole design | 3 |
| 061 | Library Management System (part 1 of 2) | books, copies and loans | 5 |
| 062 | Library Management System (part 2 of 2) | holds and late fees | 5 |
| 063 | Movie Ticket Booking (part 1 of 2) | shows and seats | 4 |
| 064 | Movie Ticket Booking (part 2 of 2) | holding a seat without double booking | 4 |
| 065 | Rate Limiter (part 1 of 2) | fixed and sliding windows | 3 |
| 066 | Rate Limiter (part 2 of 2) | token bucket and many threads | 3 |
| 067 | Food Delivery (part 1 of 2) | restaurants, carts and orders | 5 |
| 068 | Food Delivery (part 2 of 2) | order states and delivery matching | 5 |
| 069 | Chess Game (part 1 of 2) | board and piece moves | 5 |
| 070 | Chess Game (part 2 of 2) | check, turns and undo | 5 |
| 071 | Publish-Subscribe System (part 1 of 2) | topics and subscribers | 4 |
| 072 | Publish-Subscribe System (part 2 of 2) | slow subscribers and retries | 4 |
| 073 | Car Rental System | the whole design | 4 |
| 074 | ATM | the whole design | 3 |
| 075 | Meeting Room Scheduler | the whole design | 3 |
| 076 | Hotel Booking | the whole design | 3 |
| 077 | Stock Trading System (part 1 of 2) | orders and accounts | 4 |
| 078 | Stock Trading System (part 2 of 2) | matching buyers with sellers | 4 |
| 079 | In-Memory File System (part 1 of 2) | files, folders and paths | 2 |
| 080 | In-Memory File System (part 2 of 2) | search with filters | 2 |
| 081 | Ride-Sharing App (part 1 of 2) | riders, drivers and trips | 2 |
| 082 | Ride-Sharing App (part 2 of 2) | matching and prices | 2 |
| 083 | Text Editor with Undo | the whole design | 2 |
| 084 | Leaderboard | the whole design | 2 |
| 085 | Hit Counter | the whole design | 2 |
| 086 | Online Auction | the whole design | 2 |
| 087 | Task Manager | the whole design | 2 |
| 088 | Pizza Pricing | the whole design | 1 |
