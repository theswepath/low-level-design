package main

import "testing"

func check(t *testing.T, got, want string) {
	t.Helper()
	if got != want {
		t.Fatalf("got %q, want %q", got, want)
	}
}

func Test_same_checkout_works_with_both_companies(t *testing.T) {
	check(t, NewCheckout(&SwiftPayProcessor{}).Buy("Pie", "4242", 900), "Pie: paid, receipt swift-1")
	check(t, NewCheckout(&PennyPayProcessor{}).Buy("Pie", "4242", 900), "Pie: paid, receipt penny-1")
}

func Test_declined_card_is_not_paid(t *testing.T) {
	for _, p := range []PaymentProcessor{&SwiftPayProcessor{}, &PennyPayProcessor{}} {
		check(t, NewCheckout(p).Buy("Pie", "0000", 900), "Pie: card declined")
	}
}

func Test_penny_pay_gets_dollars_as_text(t *testing.T) {
	check(t, dollars(2450), "24.50")
	check(t, dollars(905), "9.05")
}

type alwaysNo struct{}

func (alwaysNo) Pay(card string, cents int) PaymentResult { return PaymentResult{} }

func Test_checkout_accepts_a_company_it_has_never_seen(t *testing.T) {
	check(t, NewCheckout(alwaysNo{}).Buy("Pie", "4242", 900), "Pie: card declined")
}
