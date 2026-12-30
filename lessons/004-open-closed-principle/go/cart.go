package main

// Cart is what somebody wants to buy. Money is kept in whole cents, so nothing gets rounded by surprise.
type Cart struct {
	Prices     []int
	FirstOrder bool
}

func (c Cart) Total() int {
	total := 0
	for _, price := range c.Prices {
		total += price
	}
	return total
}
