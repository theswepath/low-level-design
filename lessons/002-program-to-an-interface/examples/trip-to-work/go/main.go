package main

import "fmt"

func main() {
	trip := TripToWork{6}
	fmt.Println(trip.Plan(Bike{}))
	fmt.Println(trip.Plan(Bus{6}))
}
