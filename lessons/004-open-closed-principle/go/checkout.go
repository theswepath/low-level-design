package main

// Checkout knows the shop's rule: each customer gets the one offer that saves them the most.
type Checkout struct {
	Discounts []Discount
}

func (c Checkout) Total(cart Cart) int {
	off := 0
	for _, d := range c.Discounts {
		off = max(off, d.CentsOff(cart))
	}
	return max(0, cart.Total()-off)
}
