package main

// Card is the card the trip was paid with. It counts what has come back, in whole cents.
type Card struct {
	Balance int
}

func (c *Card) Add(cents int) { c.Balance += cents }
