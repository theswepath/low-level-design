package main

import "testing"

func check[T comparable](t *testing.T, got, want T) {
	t.Helper()
	if got != want {
		t.Fatalf("got %v, want %v", got, want)
	}
}

var (
	two   = Checkout{[]Discount{BigOrder{}, FirstOrder{}}}
	three = Checkout{[]Discount{BigOrder{}, FirstOrder{}, ThirdPlantFree{}}}
	theo  = Cart{Prices: []int{6000, 2000}, FirstOrder: true}
)

func Test_small_order_pays_full_price(t *testing.T) {
	check(t, two.Total(Cart{Prices: []int{4999}}), 4999)
}

func Test_big_order_gets_ten_percent_off(t *testing.T) {
	check(t, two.Total(Cart{Prices: []int{5000}}), 4500)
}

func Test_first_order_gets_five_dollars_off(t *testing.T) {
	check(t, two.Total(Cart{Prices: []int{2000}, FirstOrder: true}), 1500)
}

func Test_third_plant_free_picks_the_cheapest(t *testing.T) {
	check(t, ThirdPlantFree{}.CentsOff(Cart{Prices: []int{3000, 900, 1500}}), 900)
	check(t, ThirdPlantFree{}.CentsOff(Cart{Prices: []int{3000, 900}}), 0)
}

func Test_customer_gets_the_best_offer(t *testing.T) {
	flipped := Checkout{[]Discount{FirstOrder{}, BigOrder{}}} // the order of the list must not matter
	check(t, two.Total(theo), 7200)
	check(t, flipped.Total(theo), 7200)
}

func Test_new_offer_leaves_old_totals_alone(t *testing.T) {
	check(t, three.Total(theo), two.Total(theo))
}

func Test_nobody_pays_less_than_zero(t *testing.T) {
	check(t, two.Total(Cart{Prices: []int{300}, FirstOrder: true}), 0)
}
