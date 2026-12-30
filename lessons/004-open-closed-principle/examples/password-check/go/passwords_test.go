package main

import "testing"

func check(t *testing.T, password, want string) {
	t.Helper()
	form := SignUpForm{[]Rule{LongEnough{}, HasNumber{}, NoSpaces{}}}
	if got := form.Check(password); got != want {
		t.Fatalf("got %q, want %q", got, want)
	}
}

func Test_good_password_has_nothing_to_fix(t *testing.T) { check(t, "bluebird9", "looks good") }

func Test_short_password_is_told_so(t *testing.T) { check(t, "bird9", "make it 8 or longer") }

func Test_every_broken_rule_is_listed(t *testing.T) {
	check(t, "a b", "make it 8 or longer; add a number; leave out the spaces")
}
