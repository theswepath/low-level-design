package main

import "testing"

func check(t *testing.T, trip Trip, want string) {
	t.Helper()
	suitcase := Suitcase{[]Reason{Always{}, Rain{}, Beach{}}}
	if got := suitcase.PackFor(trip); got != want {
		t.Fatalf("got %q, want %q", got, want)
	}
}

func Test_sunny_day_at_home_needs_only_the_basics(t *testing.T) {
	check(t, Trip{"Home", false}, "keys, phone")
}

func Test_rain_brings_an_umbrella(t *testing.T) {
	check(t, Trip{"City", true}, "keys, phone, umbrella")
}

func Test_beach_in_the_rain_packs_for_both(t *testing.T) {
	check(t, Trip{"Beach", true}, "keys, phone, umbrella, towel, sunscreen")
}
