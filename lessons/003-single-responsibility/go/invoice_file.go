package main

import (
	"fmt"
	"math"
	"strconv"
	"strings"
)

// InvoiceFile knows the text in a saved file: how to write it, and how to read it back.
// Change it when the file format changes.
type InvoiceFile struct{}

func (InvoiceFile) Write(v Invoice) string {
	text := ""
	for _, i := range v.Items {
		text += i.Name + ": " + plain(i.Cents) + "\n"
	}
	return text
}

func plain(cents int) string { return fmt.Sprintf("%.2f", float64(cents)/100) }

func (InvoiceFile) Read(text string) (Invoice, error) {
	var items []Item
	for _, row := range strings.Split(strings.TrimSpace(text), "\n") {
		split := strings.LastIndex(row, ": ") // the last one, because a name can have a colon too
		if split < 0 {
			return Invoice{}, fmt.Errorf("no price in %q", row)
		}
		dollars, err := strconv.ParseFloat(row[split+2:], 64)
		if err != nil {
			return Invoice{}, err
		}
		items = append(items, Item{row[:split], int(math.Round(dollars * 100))})
	}
	return Invoice{items}, nil
}
