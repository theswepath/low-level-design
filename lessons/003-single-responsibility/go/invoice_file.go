package main

import (
	"fmt"
	"strconv"
	"strings"
)

// InvoiceFile knows what the text in a saved file looks like.
type InvoiceFile struct{}

func (InvoiceFile) Write(inv Invoice) string {
	var text strings.Builder
	for _, item := range inv.Items {
		fmt.Fprintf(&text, "%s: %d\n", item.Name, item.Cents)
	}
	return text.String()
}

func (InvoiceFile) Read(text string) (Invoice, error) {
	var inv Invoice
	for _, row := range strings.Split(strings.TrimSuffix(text, "\n"), "\n") {
		if row == "" {
			continue
		}
		split := strings.LastIndex(row, ": ") // the last one, because a name can have a colon too
		if split < 0 {
			return Invoice{}, fmt.Errorf("no price in %q", row)
		}
		cents, err := strconv.Atoi(row[split+2:])
		if err != nil {
			return Invoice{}, err
		}
		inv.Items = append(inv.Items, Item{row[:split], cents})
	}
	return inv, nil
}
