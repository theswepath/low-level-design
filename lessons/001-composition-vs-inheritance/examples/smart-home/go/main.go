package main

import (
	"fmt"
	"strings"
)

func main() {
	home := &Home{}
	home.Add(Lamp{"Bedroom lamp"})
	home.Add(Thermostat{18})
	fmt.Println(strings.Join(home.GoodNight(), "\n"))

	fmt.Println("--- after buying a door lock ---")
	home.Add(DoorLock{"Front door"})
	fmt.Println(strings.Join(home.GoodNight(), "\n"))
}
