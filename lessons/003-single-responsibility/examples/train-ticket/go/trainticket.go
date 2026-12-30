package main

import (
	"fmt"
	"strings"
)

// Ticket holds the facts: where, and when. Not how they look anywhere.
type Ticket struct {
	City         string
	Hour, Minute int
}

// TicketScreen is for the traveler. Change it when people want a friendlier screen.
type TicketScreen struct{}

func (TicketScreen) Show(t Ticket) string {
	hour, half := t.Hour%12, "PM"
	if hour == 0 {
		hour = 12
	}
	if t.Hour < 12 {
		half = "AM"
	}
	return fmt.Sprintf("To %s at %d:%02d %s", t.City, hour, t.Minute, half)
}

// GateCode is for the gate machine. Change it only when the machine changes.
type GateCode struct{}

func (GateCode) Of(t Ticket) string {
	return fmt.Sprintf("%s-%02d%02d", strings.ToUpper(t.City), t.Hour, t.Minute)
}
