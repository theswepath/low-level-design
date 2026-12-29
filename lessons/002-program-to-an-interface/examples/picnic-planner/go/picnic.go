package main

import "fmt"

type Forecast interface {
	RainChance(day string) int
}

// PhoneApp is a pretend weather app. A real one would ask a weather service.
type PhoneApp struct{}

func (PhoneApp) RainChance(day string) int {
	switch day {
	case "Saturday":
		return 20
	case "Sunday":
		return 70
	}
	return 50
}

// GrandpasKnee needs no internet. If the knee aches, rain is coming.
type GrandpasKnee struct{ Aches bool }

func (k GrandpasKnee) RainChance(day string) int {
	if k.Aches {
		return 90
	}
	return 10
}

// PicnicPlanner asks for a chance of rain. It never asks where the number came from.
type PicnicPlanner struct{ Forecast Forecast }

func (p PicnicPlanner) Plan(day string) string {
	chance := p.Forecast.RainChance(day)
	idea := "eat on the sofa"
	if chance < 50 {
		idea = "pack the sandwiches"
	}
	return fmt.Sprintf("%s: %d%% chance of rain, %s", day, chance, idea)
}
