package main

// Ticket holds only what every ticket can really promise.
type Ticket interface {
	Rider() string
	Price() int
	Terms() string
}

// Refundable is a ticket that promises one thing more.
type Refundable interface {
	Ticket
	// RefundTo puts the full price back on the card.
	RefundTo(card *Card)
}

// booking is the part that every ticket has.
type booking struct {
	rider string
	price int
}

func (b booking) Rider() string { return b.rider }
func (b booking) Price() int    { return b.price }

// FlexTicket costs more, and you get your money back if you cancel.
type FlexTicket struct{ booking }

func (FlexTicket) Terms() string         { return "money back if you cancel" }
func (t FlexTicket) RefundTo(card *Card) { card.Add(t.price) }

// SaverTicket is cheap, and honest about it: it never says it can be refunded.
type SaverTicket struct{ booking }

func (SaverTicket) Terms() string { return "no refunds" }
