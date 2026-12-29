package main

import "fmt"

type PaymentMethod interface {
	Name() string
	Pay(cents int) bool
}

// Card is a pretend card: it approves up to a limit. A real one would call a payment provider.
type Card struct{ LimitCents int }

func (Card) Name() string         { return "Card" }
func (c Card) Pay(cents int) bool { return cents <= c.LimitCents }

type GiftCard struct{ BalanceCents int }

func (*GiftCard) Name() string { return "gift card" }

func (g *GiftCard) Pay(cents int) bool {
	if cents > g.BalanceCents {
		return false
	}
	g.BalanceCents -= cents
	return true
}

// Checkout HAS a payment method. CardCheckout and GiftCardCheckout are never needed.
type Checkout struct {
	Email  string
	Method PaymentMethod
}

func (c *Checkout) PayWith(method PaymentMethod) { c.Method = method }

func (c *Checkout) Finish(cents int) string {
	if !c.Method.Pay(cents) {
		return c.Method.Name() + " declined"
	}
	return fmt.Sprintf("Paid $%d.%02d with %s, receipt sent to %s", cents/100, cents%100, c.Method.Name(), c.Email)
}
