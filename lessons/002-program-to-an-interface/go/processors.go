package main

import "fmt"

// One type per company. Each keeps the PaymentProcessor promise in its own way.

type SwiftPayProcessor struct{ swift SwiftPay }

func (p *SwiftPayProcessor) Pay(card string, cents int) PaymentResult {
	reply := p.swift.Charge(card, cents, "USD")
	return PaymentResult{reply.Status == 200, reply.ChargeID}
}

type PennyPayProcessor struct{ penny PennyPay }

func (p *PennyPayProcessor) Pay(card string, cents int) PaymentResult {
	ok, reference := p.penny.Send(card, dollars(cents))
	return PaymentResult{ok, reference}
}

// dollars turns 2450 cents into "24.50". Whole numbers all the way, so no rounding surprises.
func dollars(cents int) string {
	return fmt.Sprintf("%d.%02d", cents/100, cents%100)
}
