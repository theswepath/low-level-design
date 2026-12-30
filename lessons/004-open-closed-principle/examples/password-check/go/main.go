package main

import "fmt"

func main() {
	form := SignUpForm{[]Rule{LongEnough{}, HasNumber{}, NoSpaces{}}}
	for _, password := range []string{"sunflower", "rose 7", "sunflower42"} {
		fmt.Printf("%s: %s\n", password, form.Check(password))
	}
}
