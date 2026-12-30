package main

import (
	"fmt"
	"strings"
)

// InvoicePrinter knows how an invoice looks on paper.
type InvoicePrinter struct{}

func (InvoicePrinter) Print(inv Invoice) string {
	var page strings.Builder
	for _, item := range inv.Items {
		fmt.Fprintf(&page, "%s: %s\n", item.Name, dollars(item.Cents))
	}
	return page.String() + "Total: " + dollars(inv.Total())
}

// dollars turns 1850 cents into "$18.50".
func dollars(cents int) string {
	return fmt.Sprintf("$%d.%02d", cents/100, cents%100)
}
