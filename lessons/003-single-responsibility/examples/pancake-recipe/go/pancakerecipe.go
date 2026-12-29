package main

import "fmt"

// Recipe knows the amounts. Change it when the pancakes taste wrong.
type Recipe struct{ People int }

func (r Recipe) Eggs() int       { return r.People }
func (r Recipe) FlourGrams() int { return r.People * 125 }

// KitchenCard is for the cook. Change it when the instructions are confusing.
type KitchenCard struct{}

func (KitchenCard) Text(r Recipe) string {
	return fmt.Sprintf("Whisk %d eggs into %d g of flour", r.Eggs(), r.FlourGrams())
}

// ShoppingList is for the shop, which sells eggs in sixes and flour by the kilo.
// Change it when the packs change.
type ShoppingList struct{}

func (ShoppingList) Text(r Recipe) string {
	return fmt.Sprintf("Buy: %s of 6 eggs, %s of flour",
		count(packs(r.Eggs(), 6), "box", "boxes"), count(packs(r.FlourGrams(), 1000), "bag", "bags"))
}

func packs(need, size int) int { return (need + size - 1) / size }

func count(n int, one, many string) string {
	if n == 1 {
		return "1 " + one
	}
	return fmt.Sprintf("%d %s", n, many)
}
