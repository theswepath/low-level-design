package main

import "testing"

func check[T comparable](t *testing.T, got, want T) {
	t.Helper()
	if got != want {
		t.Fatalf("got %v, want %v", got, want)
	}
}

var cats = Score{"Cats", []int{5, 0, 9}}

func Test_score_adds_up_the_rounds(t *testing.T) { check(t, cats.Total(), 14) }

func Test_host_reads_out_a_friendly_line(t *testing.T) {
	check(t, QuizHost{}.Announce(cats), "The Cats have 14 points. Well played!")
}

func Test_score_sheet_keeps_every_round(t *testing.T) {
	check(t, ScoreSheet{}.Row(cats), "Cats;5;0;9")
}
