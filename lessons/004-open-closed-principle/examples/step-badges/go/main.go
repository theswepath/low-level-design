package main

import "fmt"

func show(day string, walk Walk, board BadgeBoard) {
	fmt.Printf("%s: %d steps at %d:00, %s\n", day, walk.Steps, walk.StartHour, board.EarnedBy(walk))
}

func main() {
	board := BadgeBoard{[]Badge{TenThousand{}, EarlyBird{}}}
	show("Mon", Walk{4000, 9}, board)
	show("Tue", Walk{12000, 6}, board)
}
