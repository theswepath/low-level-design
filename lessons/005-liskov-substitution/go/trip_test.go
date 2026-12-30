package main

import "testing"

func check[T comparable](t *testing.T, got, want T) {
	t.Helper()
	if got != want {
		t.Fatalf("got %v, want %v", got, want)
	}
}

// keepsItsPromise is one check for every refundable ticket, including the ones nobody has written yet.
func keepsItsPromise(ticket Refundable) bool {
	card := &Card{}
	ticket.RefundTo(card)
	return card.Balance == ticket.Price()
}

// GroupTicket is a kind of ticket that Trip has never heard of.
type GroupTicket struct{ booking }

func (GroupTicket) Terms() string         { return "money back if you cancel" }
func (t GroupTicket) RefundTo(card *Card) { card.Add(t.price) }

// HalfBackTicket compiles, but it only gives half the money back.
type HalfBackTicket struct{ booking }

func (HalfBackTicket) Terms() string         { return "half your money back" }
func (t HalfBackTicket) RefundTo(card *Card) { card.Add(t.price / 2) }

func cancel(tickets ...Ticket) int {
	card := &Card{}
	Trip{tickets}.Cancel(card)
	return card.Balance
}

var (
	grace = FlexTicket{booking{"Grace", 6000}}
	luke  = SaverTicket{booking{"Luke", 2500}}
	dev   = FlexTicket{booking{"Dev", 4000}}
)

func Test_flex_ticket_gives_the_full_price_back(t *testing.T) {
	check(t, keepsItsPromise(grace), true)
}

func Test_saver_ticket_is_never_refundable(t *testing.T) {
	_, ok := Ticket(luke).(Refundable)
	check(t, ok, false)
	check(t, cancel(luke), 0)
}

func Test_trip_refunds_only_what_was_promised(t *testing.T) {
	check(t, cancel(grace, luke, dev), 10000)
}

func Test_order_of_the_tickets_does_not_matter(t *testing.T) {
	check(t, cancel(luke, dev, grace), 10000)
}

func Test_trip_refunds_a_ticket_it_has_never_seen(t *testing.T) {
	club := GroupTicket{booking{"Club", 4 * 1500}}
	check(t, keepsItsPromise(club), true)
	check(t, cancel(luke, club), 6000)
}

func Test_broken_promise_is_caught(t *testing.T) {
	check(t, keepsItsPromise(HalfBackTicket{booking{"Dev", 4000}}), false)
}

func Test_every_ticket_can_say_its_terms(t *testing.T) {
	check(t, grace.Terms(), "money back if you cancel")
	check(t, luke.Terms(), "no refunds")
}
