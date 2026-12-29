package main

import "testing"

func check(t *testing.T, got, want string) {
	t.Helper()
	if got != want {
		t.Fatalf("got %q, want %q", got, want)
	}
}

func Test_bike_time_depends_on_distance(t *testing.T) {
	check(t, TripToWork{3}.Plan(Bike{}), "Leave 12 minutes before work")
}

func Test_bus_adds_the_wait(t *testing.T) {
	check(t, TripToWork{3}.Plan(Bus{10}), "Leave 16 minutes before work")
}

type teleporter struct{}

func (teleporter) MinutesFor(int) int { return 0 }

func Test_trip_works_with_any_ride(t *testing.T) {
	check(t, TripToWork{3}.Plan(teleporter{}), "Leave 0 minutes before work")
}
