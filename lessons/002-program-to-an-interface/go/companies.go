package main

import "fmt"

// Two made-up payment companies. Pretend we can't change this code. Both decline card 0000.

// SwiftPay counts in cents, and answers with a status, like a web page does.
type SwiftPay struct{}

type SwiftReply struct {
	Status  int
	Message string
}

func (SwiftPay) Charge(card string, cents int) SwiftReply {
	if card == "0000" {
		return SwiftReply{Status: 402}
	}
	return SwiftReply{200, fmt.Sprintf("charged $%.2f", float64(cents)/100)}
}

// PennyPay counts in dollars, and answers yes or no.
type PennyPay struct{}

func (PennyPay) Charge(card string, dollars float64) (ok bool, message string) {
	if card == "0000" {
		return false, ""
	}
	return true, fmt.Sprintf("charged $%.2f", dollars)
}
