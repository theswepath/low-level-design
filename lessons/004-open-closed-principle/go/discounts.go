package main

import "slices"

// Discount is one offer. Zero cents off means "not for this cart".
type Discount interface {
	CentsOff(cart Cart) int
}

// BigOrder takes ten percent off when the plants add up to $50 or more.
type BigOrder struct{}

func (BigOrder) CentsOff(cart Cart) int {
	if cart.Total() < 5000 {
		return 0
	}
	return cart.Total() / 10
}

// FirstOrder takes five dollars off somebody's first order.
type FirstOrder struct{}

func (FirstOrder) CentsOff(cart Cart) int {
	if cart.FirstOrder {
		return 500
	}
	return 0
}

// ThirdPlantFree makes the cheapest plant free when somebody buys three or more.
type ThirdPlantFree struct{}

func (ThirdPlantFree) CentsOff(cart Cart) int {
	if len(cart.Prices) < 3 {
		return 0
	}
	return slices.Min(cart.Prices)
}
