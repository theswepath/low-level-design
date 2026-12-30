package main

import "fmt"

func main() {
	recipe := Recipe{6}
	fmt.Println(KitchenCard{}.Text(recipe))
	fmt.Println(ShoppingList{}.Text(recipe))
}
