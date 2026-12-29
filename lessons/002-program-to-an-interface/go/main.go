package main

import "fmt"

func main() {
	shop := NewCheckout(&SwiftPayProcessor{})
	fmt.Println(shop.Buy("Lemon cake", "4242", 2450))

	shop = NewCheckout(&PennyPayProcessor{})
	fmt.Println(shop.Buy("Lemon cake", "4242", 2450))
	fmt.Println(shop.Buy("Birthday cake", "0000", 3900))
}
