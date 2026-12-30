package main

import "testing"

func check[T comparable](t *testing.T, got, want T) {
	t.Helper()
	if got != want {
		t.Fatalf("got %v, want %v", got, want)
	}
}

func Test_screen_shows_a_friendly_time(t *testing.T) {
	check(t, TicketScreen{}.Show(Ticket{"York", 9, 30}), "To York at 9:30 AM")
}

func Test_noon_and_midnight_read_correctly(t *testing.T) {
	check(t, TicketScreen{}.Show(Ticket{"York", 12, 0}), "To York at 12:00 PM")
	check(t, TicketScreen{}.Show(Ticket{"York", 0, 15}), "To York at 12:15 AM")
}

func Test_gate_code_keeps_the_24_hour_time(t *testing.T) {
	check(t, GateCode{}.Of(Ticket{"York", 9, 30}), "YORK-0930")
}
