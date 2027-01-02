package main

// PaymentResult is the answer in the checkout's own words.
type PaymentResult struct {
	Approved bool
	Message  string
}

// PaymentProcessor is what the checkout needs. The price is always in cents.
type PaymentProcessor interface {
	Pay(card string, cents int) PaymentResult
}

// Checkout never names a payment company.
type Checkout struct {
	Processor PaymentProcessor
}

func (c Checkout) Buy(item, card string, cents int) string {
	result := c.Processor.Pay(card, cents)
	if !result.Approved {
		return item + ": card declined"
	}
	return item + ": " + result.Message
}
