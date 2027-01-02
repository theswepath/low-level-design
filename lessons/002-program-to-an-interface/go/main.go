package main

import "fmt"

func main() {
	fmt.Println("Through SwiftPay")
	shop := Checkout{SwiftPayProcessor{}}
	fmt.Println(shop.Buy("Lemon cake", "4242", 2450))

	fmt.Println("After the swap to PennyPay")
	shop = Checkout{PennyPayProcessor{}}
	fmt.Println(shop.Buy("Lemon cake", "4242", 2450))
	fmt.Println(shop.Buy("Birthday cake", "0000", 3900))
}
