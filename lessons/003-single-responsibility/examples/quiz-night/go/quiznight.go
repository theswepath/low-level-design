package main

import "fmt"

// Score knows the points. Change it when the quiz rules change.
type Score struct {
	Team   string
	Rounds []int
}

func (s Score) Total() int {
	total := 0
	for _, points := range s.Rounds {
		total += points
	}
	return total
}

// QuizHost is for the room. Change it when the jokes get old.
type QuizHost struct{}

func (QuizHost) Announce(s Score) string {
	return fmt.Sprintf("The %s have %d points. Well played!", s.Team, s.Total())
}

// ScoreSheet is for the spreadsheet. Change it when the columns change.
type ScoreSheet struct{}

func (ScoreSheet) Row(s Score) string {
	row := s.Team
	for _, points := range s.Rounds {
		row += fmt.Sprintf(";%d", points)
	}
	return row
}
