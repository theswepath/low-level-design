package main

import "fmt"

func dollars(cents int) string {
	return fmt.Sprintf("$%d.%02d", cents/100, cents%100)
}

func main() {
	tickets := []Ticket{
		FlexTicket{booking{"Grace", 6000}},
		SaverTicket{booking{"Luke", 2500}},
		FlexTicket{booking{"Dev", 4000}},
	}
	card := &Card{}

	fmt.Println("The tickets")
	for _, t := range tickets {
		fmt.Printf("%s: %s, %s\n", t.Rider(), dollars(t.Price()), t.Terms())
	}

	fmt.Println("Grace cancels the trip")
	Trip{tickets}.Cancel(card)
	fmt.Println("Back on the card: " + dollars(card.Balance))
}
