package main

import "fmt"

func dollars(cents int) string {
	return fmt.Sprintf("$%d.%02d", cents/100, cents%100)
}

func show(name string, cart Cart, checkout Checkout) {
	fmt.Printf("%s: %s, pays %s\n", name, dollars(cart.Total()), dollars(checkout.Total(cart)))
}

func main() {
	theo := Cart{Prices: []int{6000, 2000}, FirstOrder: true}
	ivy := Cart{Prices: []int{2000, 2000, 2000}}

	today := Checkout{[]Discount{BigOrder{}, FirstOrder{}}}
	nextWeek := Checkout{[]Discount{BigOrder{}, FirstOrder{}, ThirdPlantFree{}}}

	fmt.Println("With two offers")
	show("Theo", theo, today)
	show("Ivy", ivy, today)
	fmt.Println("Then Sam adds a third")
	show("Theo", theo, nextWeek)
	show("Ivy", ivy, nextWeek)
}
