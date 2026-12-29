package main

import "testing"

func check(t *testing.T, got, want string) {
	t.Helper()
	if got != want {
		t.Fatalf("got %q, want %q", got, want)
	}
}

func Test_dry_day_means_picnic(t *testing.T) {
	check(t, PicnicPlanner{PhoneApp{}}.Plan("Saturday"), "Saturday: 20% chance of rain, pack the sandwiches")
}

func Test_wet_day_means_stay_in(t *testing.T) {
	check(t, PicnicPlanner{PhoneApp{}}.Plan("Sunday"), "Sunday: 70% chance of rain, eat on the sofa")
}

type desert struct{}

func (desert) RainChance(string) int { return 0 }

func Test_planner_trusts_any_forecast(t *testing.T) {
	check(t, PicnicPlanner{desert{}}.Plan("Friday"), "Friday: 0% chance of rain, pack the sandwiches")
}
