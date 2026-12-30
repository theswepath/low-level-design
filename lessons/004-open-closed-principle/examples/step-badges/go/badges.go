package main

import "strings"

type Walk struct {
	Steps     int
	StartHour int
}

// Badge decides for itself whether a walk earns it.
type Badge interface {
	Name() string
	EarnedBy(walk Walk) bool
}

type TenThousand struct{}

func (TenThousand) Name() string            { return "Ten Thousand" }
func (TenThousand) EarnedBy(walk Walk) bool { return walk.Steps >= 10_000 }

type EarlyBird struct{}

func (EarlyBird) Name() string            { return "Early Bird" }
func (EarlyBird) EarnedBy(walk Walk) bool { return walk.StartHour < 7 }

// BadgeBoard collects what a walk earned. A new badge can't hide an old one.
type BadgeBoard struct {
	Badges []Badge
}

func (b BadgeBoard) EarnedBy(walk Walk) string {
	var names []string
	for _, badge := range b.Badges {
		if badge.EarnedBy(walk) {
			names = append(names, badge.Name())
		}
	}
	if len(names) == 0 {
		return "no badges yet"
	}
	return strings.Join(names, " + ")
}
