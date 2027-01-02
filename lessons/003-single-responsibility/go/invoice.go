package main

// Item is one line on the invoice. Money is kept in whole cents, so nothing gets rounded by surprise.
type Item struct {
	Name  string
	Cents int
}

// Invoice knows the items and the sums. Change it when Maya charges in a new way.
type Invoice struct{ Items []Item }

func (v Invoice) Total() int {
	total := 0
	for _, i := range v.Items {
		total += i.Cents
	}
	return total
}
