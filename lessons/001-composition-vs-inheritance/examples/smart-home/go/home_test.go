package main

import (
	"reflect"
	"testing"
)

type fan struct{}

func (fan) GoodNight() string { return "Fan is off" }

func check(t *testing.T, home *Home, want []string) {
	t.Helper()
	if got := home.GoodNight(); !reflect.DeepEqual(got, want) {
		t.Fatalf("got %v, want %v", got, want)
	}
}

func Test_good_night_reaches_every_device(t *testing.T) {
	check(t, &Home{[]Device{Lamp{"Lamp"}, Thermostat{18}}}, []string{"Lamp is off", "Thermostat set to 18 C"})
}

func Test_empty_room_does_nothing(t *testing.T) { check(t, &Home{}, []string{}) }

func Test_new_device_joins_the_routine(t *testing.T) {
	home := &Home{[]Device{Lamp{"Lamp"}}}
	home.Add(fan{})
	check(t, home, []string{"Lamp is off", "Fan is off"})
}
