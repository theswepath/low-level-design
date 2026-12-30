package main

// Item is one thing on the invoice. Money is kept in whole cents, so nothing gets rounded.
type Item struct {
	Name  string
	Cents int
}

// Invoice knows what was done and what it adds up to. Nothing about paper, nothing about files.
type Invoice struct {
	Items []Item
}

func (inv Invoice) Total() int {
	total := 0
	for _, item := range inv.Items {
		total += item.Cents
	}
	return total
}
