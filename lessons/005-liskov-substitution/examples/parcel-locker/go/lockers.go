package main

import "fmt"

const PromisedKilos = 10

type Parcel struct {
	Name  string
	Kilos int
}

// Locker makes one promise: any parcel up to 10 kilos fits. A stand-in may take more, never less.
type Locker interface {
	Name() string
	Store(p Parcel) bool
}

type StationLocker string

func (l StationLocker) Name() string      { return string(l) }
func (StationLocker) Store(p Parcel) bool { return p.Kilos <= PromisedKilos }

// GarageLocker takes up to 25 kilos. It asks for less from the courier, so it can stand in anywhere.
type GarageLocker string

func (l GarageLocker) Name() string      { return string(l) }
func (GarageLocker) Store(p Parcel) bool { return p.Kilos <= 25 }

// LetterBox only takes 1 kilo. It looks like a small locker, but it can't keep the promise, so it isn't one.
type LetterBox string

func (LetterBox) Post(p Parcel) bool { return p.Kilos <= 1 }

// Courier goes round the lockers in turn. It trusts the promise, so it never asks which kind it has.
type Courier struct {
	Log         []string
	CarriedHome int
}

func (c *Courier) Deliver(parcels []Parcel, lockers []Locker) {
	for i, p := range parcels {
		locker := lockers[i%len(lockers)]
		if locker.Store(p) {
			c.Log = append(c.Log, fmt.Sprintf("%s, %d kg: %s", p.Name, p.Kilos, locker.Name()))
		} else {
			c.CarriedHome++
		}
	}
}
