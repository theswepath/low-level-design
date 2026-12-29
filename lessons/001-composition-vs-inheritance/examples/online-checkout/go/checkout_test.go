package main

import "testing"

const paid = "Paid $5.00 with Card, receipt sent to a@example.com"

func check(t *testing.T, got, want string) {
	t.Helper()
	if got != want {
		t.Fatalf("got %q, want %q", got, want)
	}
}

func Test_pays_with_the_chosen_method(t *testing.T) {
	check(t, (&Checkout{"a@example.com", Card{1000}}).Finish(500), paid)
}

func Test_failed_payment_sends_no_receipt(t *testing.T) {
	check(t, (&Checkout{"a@example.com", &GiftCard{100}}).Finish(500), "gift card declined")
}

func Test_method_can_change_before_paying(t *testing.T) {
	checkout := &Checkout{"a@example.com", &GiftCard{100}}
	checkout.PayWith(Card{1000})
	check(t, checkout.Finish(500), paid)
}
