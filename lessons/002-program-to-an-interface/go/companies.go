package main

import "fmt"

// Two made-up payment companies. Pretend we can't change this code. Both decline card 0000.

type SwiftReply struct {
	Status   int
	ChargeID string
}

type SwiftPay struct{ charges int }

func (s *SwiftPay) Charge(card string, cents int, currency string) SwiftReply {
	if card == "0000" {
		return SwiftReply{Status: 402}
	}
	s.charges++
	return SwiftReply{200, fmt.Sprintf("swift-%d", s.charges)}
}

type PennyPay struct{ payments int }

func (p *PennyPay) Send(card, dollars string) (ok bool, reference string) {
	if card == "0000" {
		return false, ""
	}
	p.payments++
	return true, fmt.Sprintf("penny-%d", p.payments)
}
