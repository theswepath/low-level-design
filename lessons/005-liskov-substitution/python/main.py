from card import Card
from tickets import FlexTicket, SaverTicket
from trip import Trip


def dollars(cents: int) -> str:
    return f"${cents // 100}.{cents % 100:02}"


tickets = [FlexTicket("Grace", 6000), SaverTicket("Luke", 2500), FlexTicket("Dev", 4000)]
card = Card()

print("The tickets")
for t in tickets:
    print(f"{t.rider}: {dollars(t.price)}, {t.terms()}")

print("Grace cancels the trip")
Trip(tickets).cancel(card)
print(f"Back on the card: {dollars(card.balance)}")
