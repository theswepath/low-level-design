package main

import "fmt"

func show(name string, s Shape) {
	fmt.Printf("%s: %d by %d, glass %d\n", name, s.Width(), s.Height(), Glass(s))
}

func main() {
	holiday, square := Frame{30, 20}, SquareFrame{20}
	show("Holiday photo", holiday)
	show("Made wider", holiday.WithWidth(45))
	show("Square photo", square)
	show("Made bigger", square.WithSide(25))
}
