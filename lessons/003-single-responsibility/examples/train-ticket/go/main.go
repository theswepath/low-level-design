package main

import "fmt"

func main() {
	ticket := Ticket{"Leeds", 18, 5}
	fmt.Println(TicketScreen{}.Show(ticket))
	fmt.Println("Gate code:", GateCode{}.Of(ticket))
}
