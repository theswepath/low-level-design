package main

import "fmt"

type Extra struct {
	Name  string
	Cents int
}

// Drink HAS extras. There is no LatteWithOatMilkAndExtraShot type.
type Drink struct {
	Name      string
	BaseCents int
	Extras    []Extra
}

func (d Drink) PriceCents() int {
	total := d.BaseCents
	for _, extra := range d.Extras {
		total += extra.Cents
	}
	return total
}

func (d Drink) Label() string {
	text := d.Name
	for _, extra := range d.Extras {
		text += " + " + extra.Name
	}
	return fmt.Sprintf("%s: $%d.%02d", text, d.PriceCents()/100, d.PriceCents()%100)
}
