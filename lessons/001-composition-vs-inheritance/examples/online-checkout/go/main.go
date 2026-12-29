package main

import "fmt"

func main() {
	checkout := &Checkout{"ana@example.com", Card{2000}}
	fmt.Println(checkout.Finish(4500))

	checkout.PayWith(&GiftCard{5000})
	fmt.Println(checkout.Finish(4500))
}
