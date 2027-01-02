package main

// One type for each company. Each keeps the PaymentProcessor promise in its own way.

type SwiftPayProcessor struct{ company SwiftPay }

func (p SwiftPayProcessor) Pay(card string, cents int) PaymentResult {
	reply := p.company.Charge(card, cents)
	return PaymentResult{reply.Status == 200, reply.Message}
}

type PennyPayProcessor struct{ company PennyPay }

func (p PennyPayProcessor) Pay(card string, cents int) PaymentResult {
	ok, message := p.company.Charge(card, float64(cents)/100)
	return PaymentResult{ok, message}
}
