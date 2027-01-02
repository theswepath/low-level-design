package main

import "testing"

func check(t *testing.T, got, want string) {
	t.Helper()
	if got != want {
		t.Fatalf("got %q, want %q", got, want)
	}
}

var both = []PaymentProcessor{SwiftPayProcessor{}, PennyPayProcessor{}}

func Test_both_companies_charge_the_right_price(t *testing.T) {
	for _, p := range both {
		check(t, Checkout{p}.Buy("Pie", "4242", 905), "Pie: charged $9.05")
	}
}

func Test_declined_card_is_not_charged(t *testing.T) {
	for _, p := range both {
		check(t, Checkout{p}.Buy("Pie", "0000", 905), "Pie: card declined")
	}
}

func Test_penny_pay_is_asked_in_dollars(t *testing.T) {
	check(t, PennyPayProcessor{}.Pay("4242", 2450).Message, "charged $24.50")
}

type alwaysNo struct{}

func (alwaysNo) Pay(string, int) PaymentResult { return PaymentResult{} }

func Test_checkout_accepts_a_company_it_has_never_seen(t *testing.T) {
	check(t, Checkout{alwaysNo{}}.Buy("Pie", "4242", 905), "Pie: card declined")
}
