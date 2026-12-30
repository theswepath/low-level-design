package main

import (
	"slices"
	"testing"
)

func check[T comparable](t *testing.T, got, want T) {
	t.Helper()
	if got != want {
		t.Fatalf("got %v, want %v", got, want)
	}
}

var bell = Invoice{[]Item{{"Bell", 905}, {"Tire", 3000}}}

func sameAfterSaving(t *testing.T, inv Invoice) {
	t.Helper()
	back, err := InvoiceFile{}.Read(InvoiceFile{}.Write(inv))
	if err != nil || !slices.Equal(back.Items, inv.Items) {
		t.Fatalf("got %v (%v), want %v", back, err, inv)
	}
}

func Test_total_adds_up_the_items(t *testing.T) { check(t, bell.Total(), 3905) }

func Test_paper_shows_dollars_and_a_total(t *testing.T) {
	check(t, InvoicePrinter{}.Print(bell), "Bell: $9.05\nTire: $30.00\nTotal: $39.05")
}

func Test_file_keeps_plain_cents(t *testing.T) {
	check(t, InvoiceFile{}.Write(bell), "Bell: 905\nTire: 3000\n")
}

func Test_saved_invoice_comes_back_the_same(t *testing.T) { sameAfterSaving(t, bell) }

func Test_name_with_a_colon_survives_saving(t *testing.T) {
	sameAfterSaving(t, Invoice{[]Item{{"Wheel: front", 6000}}})
}
