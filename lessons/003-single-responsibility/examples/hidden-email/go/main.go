package main

import "fmt"

func main() {
	ana := Customer{"Ana", "ana@example.com"}
	// Stands in for a cache such as Redis. A real one is another server, and entries can expire.
	cache := map[string]string{}
	cached := CachedCustomer{}

	fmt.Println("One class writes both")
	shared := CustomerText{}
	cache["customer:7"] = shared.Write(ana)
	fmt.Println("Support screen:", shared.Write(ana))
	fmt.Println("Order email goes to:", cached.Read(cache["customer:7"]).Email)

	fmt.Println("One class each")
	cache["customer:7"] = cached.Write(ana)
	fmt.Println("Support screen:", SupportScreen{}.Show(ana))
	fmt.Println("Order email goes to:", cached.Read(cache["customer:7"]).Email)
}
