package main

import (
	"fmt"
	"log"
	"strings"
)

func main() {
	school := Invoice{[]Item{{"Piano repair", 125000}, {"Tuning", 9500}}}

	page := InvoicePrinter{}.Print(school)

	file := InvoiceFile{}
	saved := file.Write(school)
	loaded, err := file.Read(saved)
	if err != nil {
		log.Fatal(err)
	}

	for _, row := range strings.Split(page, "\n") {
		fmt.Println("Paper |", row)
	}
	for _, row := range strings.Split(strings.TrimSpace(saved), "\n") {
		fmt.Println("File  |", row)
	}
	fmt.Println("Loaded back: $" + pretty(loaded.Total()))
}
