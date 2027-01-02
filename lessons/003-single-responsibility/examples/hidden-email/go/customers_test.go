package main

import "testing"

func check[T comparable](t *testing.T, got, want T) {
	t.Helper()
	if got != want {
		t.Fatalf("got %v, want %v", got, want)
	}
}

var omar = Customer{"Diaz, Omar", "omar@example.com"}

func Test_one_text_for_both_loses_the_email(t *testing.T) {
	check(t, CachedCustomer{}.Read(CustomerText{}.Write(omar)).Email, "o***@example.com")
}

func Test_support_screen_hides_the_email(t *testing.T) {
	check(t, SupportScreen{}.Show(omar), "Diaz, Omar, o***@example.com")
}

func Test_cache_keeps_the_real_email(t *testing.T) {
	cached := CachedCustomer{}
	check(t, cached.Read(cached.Write(omar)), omar)
}
