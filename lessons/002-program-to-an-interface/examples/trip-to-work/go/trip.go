package main

import "fmt"

type Ride interface {
	MinutesFor(km int) int
}

type Bike struct{}

func (Bike) MinutesFor(km int) int { return km * 4 }

// Bus is faster, but first you wait for it.
type Bus struct{ WaitMinutes int }

func (b Bus) MinutesFor(km int) int { return b.WaitMinutes + km*2 }

// TripToWork needs one number from a ride. Pedals or an engine? Not its problem.
type TripToWork struct{ Km int }

func (t TripToWork) Plan(ride Ride) string {
	return fmt.Sprintf("Leave %d minutes before work", ride.MinutesFor(t.Km))
}
