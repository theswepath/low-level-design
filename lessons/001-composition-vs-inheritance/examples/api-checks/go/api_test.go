package main

import "testing"

func check(t *testing.T, got, want int) {
	t.Helper()
	if got != want {
		t.Fatalf("got %d, want %d", got, want)
	}
}

var stranger = Request{"", 500}

func Test_stops_at_the_first_check_that_says_no(t *testing.T) {
	check(t, Api{[]Check{LoginCheck{}, LimitCheck{}}}.Handle(stranger), 401)
	check(t, Api{[]Check{LimitCheck{}, LoginCheck{}}}.Handle(stranger), 429)
}

func Test_no_checks_lets_everyone_in(t *testing.T) {
	check(t, Api{}.Handle(stranger), 200)
}

func Test_public_page_skips_the_login_check(t *testing.T) {
	check(t, Api{[]Check{LimitCheck{}}}.Handle(Request{"", 1}), 200)
}

type closed struct{}

func (closed) Status(Request) int { return 503 }

func Test_api_accepts_a_check_it_has_never_seen(t *testing.T) {
	check(t, Api{[]Check{closed{}}}.Handle(Request{"Ana", 1}), 503)
}
