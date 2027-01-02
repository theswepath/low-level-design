package main

import (
	"reflect"
	"testing"
)

func check(t *testing.T, got, want any) {
	t.Helper()
	if !reflect.DeepEqual(got, want) {
		t.Fatalf("got %v, want %v", got, want)
	}
}

var big = Invoice{[]Item{{"Grand piano", 123456789}, {"Stool", 100000}, {"Felt", 99905}}}

func read(t *testing.T, text string) Invoice {
	t.Helper()
	v, err := InvoiceFile{}.Read(text)
	if err != nil {
		t.Fatal(err)
	}
	return v
}

func Test_total_adds_up_the_items(t *testing.T) { check(t, big.Total(), 123656694) }

func Test_paper_puts_a_comma_in_big_prices(t *testing.T) {
	check(t, InvoicePrinter{}.Print(big),
		"Grand piano  $1,234,567.89\nStool  $1,000.00\nFelt  $999.05\nTotal  $1,236,566.94")
}

func Test_file_never_has_a_comma_in_a_price(t *testing.T) {
	check(t, InvoiceFile{}.Write(big), "Grand piano: 1234567.89\nStool: 1000.00\nFelt: 999.05\n")
}

func Test_big_invoice_loads_back_the_same(t *testing.T) {
	check(t, read(t, InvoiceFile{}.Write(big)), big)
}

func Test_file_saved_before_the_split_still_loads(t *testing.T) {
	check(t, read(t, "Tuning: 95.00\n"), Invoice{[]Item{{"Tuning", 9500}}})
}

func Test_name_with_a_colon_survives_saving(t *testing.T) {
	colon := Invoice{[]Item{{"Visit: evening", 4005}}}
	check(t, read(t, InvoiceFile{}.Write(colon)), colon)
}
