package main

// Trip is some tickets, bought together.
type Trip struct {
	Tickets []Ticket
}

// Cancel refunds each ticket that promised a refund.
func (t Trip) Cancel(card *Card) {
	for _, ticket := range t.Tickets {
		if r, ok := ticket.(Refundable); ok {
			r.RefundTo(card)
		}
	}
}
