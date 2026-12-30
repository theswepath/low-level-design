package main

import "testing"

func check[T comparable](t *testing.T, got, want T) {
	t.Helper()
	if got != want {
		t.Fatalf("got %v, want %v", got, want)
	}
}

const (
	station = StationLocker("station")
	garage  = GarageLocker("garage")
)

var heaviest = Parcel{"Promised", PromisedKilos}

func Test_every_locker_takes_ten_kilos(t *testing.T) {
	for _, l := range []Locker{station, garage} {
		check(t, l.Store(heaviest), true)
	}
}

func Test_taking_more_is_fine(t *testing.T) {
	check(t, station.Store(Parcel{"Bike", 20}), false)
	check(t, garage.Store(Parcel{"Bike", 20}), true)
}

func Test_courier_never_carries_a_parcel_home(t *testing.T) {
	courier := &Courier{}
	courier.Deliver([]Parcel{heaviest, heaviest, heaviest}, []Locker{station, garage})
	check(t, len(courier.Log), 3)
	check(t, courier.CarriedHome, 0)
}
