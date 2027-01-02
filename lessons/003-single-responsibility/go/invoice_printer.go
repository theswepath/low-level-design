package main

import "fmt"

// InvoicePrinter makes the page a customer reads. Change it when the paper should look different.
type InvoicePrinter struct{}

func (InvoicePrinter) Print(v Invoice) string {
	page := ""
	for _, i := range v.Items {
		page += i.Name + "  $" + pretty(i.Cents) + "\n"
	}
	return page + "Total  $" + pretty(v.Total())
}

// pretty puts a comma after every three digits. Go's fmt package has no option for that.
func pretty(cents int) string {
	dollars := fmt.Sprint(cents / 100)
	for k := len(dollars) - 3; k > 0; k -= 3 {
		dollars = dollars[:k] + "," + dollars[k:]
	}
	return fmt.Sprintf("%s.%02d", dollars, cents%100)
}
