package main

import "testing"

func check(t *testing.T, got, want int) {
	t.Helper()
	if got != want {
		t.Fatalf("got %d, want %d", got, want)
	}
}

var shot = Extra{"extra shot", 80}

func Test_plain_drink_costs_its_base_price(t *testing.T) {
	check(t, Drink{"Latte", 400, nil}.PriceCents(), 400)
}

func Test_extras_add_to_the_price(t *testing.T) {
	check(t, Drink{"Latte", 400, []Extra{{"oat milk", 70}, shot}}.PriceCents(), 550)
}

func Test_same_extra_can_be_added_twice(t *testing.T) {
	check(t, Drink{"Latte", 400, []Extra{shot, shot}}.PriceCents(), 560)
}
