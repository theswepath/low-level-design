package main

import "fmt"

// Device is anything that knows what to do at bedtime.
type Device interface{ GoodNight() string }

type Lamp struct{ Name string }

func (l Lamp) GoodNight() string { return l.Name + " is off" }

type Thermostat struct{ NightCelsius int }

func (t Thermostat) GoodNight() string { return fmt.Sprintf("Thermostat set to %d C", t.NightCelsius) }

type DoorLock struct{ Door string }

func (d DoorLock) GoodNight() string { return d.Door + " is locked" }

// Home HAS devices. It never asks what each device is.
type Home struct{ devices []Device }

func (h *Home) Add(device Device) { h.devices = append(h.devices, device) }

func (h *Home) GoodNight() []string {
	done := []string{}
	for _, device := range h.devices {
		done = append(done, device.GoodNight())
	}
	return done
}
