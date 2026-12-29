package main

// PaymentResult is the answer in the checkout's own words.
type PaymentResult struct {
	Approved bool
	Receipt  string
}

// PaymentProcessor is the one promise the checkout needs.
type PaymentProcessor interface {
	Pay(card string, cents int) PaymentResult
}

// Checkout never names a payment company.
type Checkout struct {
	processor PaymentProcessor
}

func NewCheckout(processor PaymentProcessor) *Checkout {
	return &Checkout{processor: processor}
}

func (c *Checkout) Buy(item, card string, cents int) string {
	result := c.processor.Pay(card, cents)
	if !result.Approved {
		return item + ": card declined"
	}
	return item + ": paid, receipt " + result.Receipt
}
