package main

import "testing"

func check[T comparable](t *testing.T, got, want T) {
	t.Helper()
	if got != want {
		t.Fatalf("got %v, want %v", got, want)
	}
}

func Test_recipe_grows_with_the_guests(t *testing.T) {
	check(t, Recipe{2}.Eggs(), 2)
	check(t, Recipe{4}.Eggs(), 4)
	check(t, Recipe{2}.FlourGrams(), 250)
	check(t, Recipe{4}.FlourGrams(), 500)
}

func Test_kitchen_card_says_what_to_do(t *testing.T) {
	check(t, KitchenCard{}.Text(Recipe{4}), "Whisk 4 eggs into 500 g of flour")
}

func Test_shopping_list_rounds_up_to_whole_packs(t *testing.T) {
	check(t, ShoppingList{}.Text(Recipe{9}), "Buy: 2 boxes of 6 eggs, 2 bags of flour")
}
