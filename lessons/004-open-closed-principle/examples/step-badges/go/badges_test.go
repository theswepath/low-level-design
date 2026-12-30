package main

import "testing"

func check(t *testing.T, walk Walk, want string) {
	t.Helper()
	board := BadgeBoard{[]Badge{TenThousand{}, EarlyBird{}}}
	if got := board.EarnedBy(walk); got != want {
		t.Fatalf("got %q, want %q", got, want)
	}
}

func Test_short_walk_earns_nothing(t *testing.T) { check(t, Walk{9_999, 7}, "no badges yet") }

func Test_long_walk_earns_the_steps_badge(t *testing.T) { check(t, Walk{10_000, 12}, "Ten Thousand") }

func Test_one_walk_can_earn_two_badges(t *testing.T) {
	check(t, Walk{15_000, 5}, "Ten Thousand + Early Bird")
}
