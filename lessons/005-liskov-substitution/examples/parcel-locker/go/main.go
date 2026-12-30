package main

import "fmt"

func main() {
	courier := &Courier{}
	courier.Deliver(
		[]Parcel{{"Books", 9}, {"Lamp", 3}, {"Boots", 2}},
		[]Locker{StationLocker("station locker"), GarageLocker("garage locker")},
	)
	for _, line := range courier.Log {
		fmt.Println(line)
	}
	fmt.Println("Carried home:", courier.CarriedHome)
}
