package main

import "testing"

func check[T comparable](t *testing.T, got, want T) {
	t.Helper()
	if got != want {
		t.Fatalf("got %v, want %v", got, want)
	}
}

func Test_wider_frame_keeps_its_height(t *testing.T) {
	check(t, Frame{30, 20}.WithWidth(45), Frame{45, 20})
}

func Test_square_changes_both_sides(t *testing.T) {
	bigger := SquareFrame{20}.WithSide(25)
	check(t, bigger.Width(), 25)
	check(t, bigger.Height(), 25)
}

func Test_glass_works_for_every_shape(t *testing.T) {
	total := 0
	for _, s := range []Shape{Frame{30, 20}, SquareFrame{20}} {
		total += Glass(s)
	}
	check(t, total, 1000)
}
