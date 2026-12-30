package main

import "fmt"

func main() {
	suitcase := Suitcase{[]Reason{Always{}, Rain{}, Beach{}}}
	fmt.Println("City, rain:", suitcase.PackFor(Trip{"City", true}))
	fmt.Println("Beach, sun:", suitcase.PackFor(Trip{"Beach", false}))
}
