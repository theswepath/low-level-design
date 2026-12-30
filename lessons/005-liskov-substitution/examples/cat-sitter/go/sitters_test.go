package main

import "testing"

func check[T comparable](t *testing.T, got, want T) {
	t.Helper()
	if got != want {
		t.Fatalf("got %v, want %v", got, want)
	}
}

var all = []Sitter{Neighbor("Joy"), Brother("Andre"), Feeder("Feeder")}

func Test_every_sitter_leaves_a_full_bowl(t *testing.T) {
	for _, s := range all {
		cat := &Cat{}
		s.Visit(cat)
		check(t, cat.Bowl, 100)
	}
}

func Test_doing_more_is_fine(t *testing.T) {
	cat := &Cat{}
	Brother("Andre").Visit(cat)
	check(t, *cat, Cat{Bowl: 100, Treats: 1})
}

func Test_week_away_never_leaves_the_cat_hungry(t *testing.T) {
	cat := &Cat{}
	for day := 0; day < 7; day++ {
		all[day%len(all)].Visit(cat)
		check(t, cat.Bowl, 100)
		cat.Eat()
	}
}
