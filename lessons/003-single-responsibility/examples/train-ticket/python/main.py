from trainticket import GateCode, Ticket, TicketScreen

ticket = Ticket("Leeds", 18, 5)
print(TicketScreen().show(ticket))
print("Gate code:", GateCode().of(ticket))
