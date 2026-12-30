package main

import "strings"

type Trip struct {
	Place string
	Rain  bool
}

// Reason is one reason to pack something. No things means "not this time".
type Reason interface {
	Pack(trip Trip) []string
}

type Always struct{}

func (Always) Pack(Trip) []string { return []string{"keys", "phone"} }

type Rain struct{}

func (Rain) Pack(trip Trip) []string {
	if trip.Rain {
		return []string{"umbrella"}
	}
	return nil
}

type Beach struct{}

func (Beach) Pack(trip Trip) []string {
	if trip.Place == "Beach" {
		return []string{"towel", "sunscreen"}
	}
	return nil
}

// Suitcase asks every reason what to bring. It never needs to know what the reasons are.
type Suitcase struct {
	Reasons []Reason
}

func (s Suitcase) PackFor(trip Trip) string {
	var things []string
	for _, r := range s.Reasons {
		things = append(things, r.Pack(trip)...)
	}
	return strings.Join(things, ", ")
}
