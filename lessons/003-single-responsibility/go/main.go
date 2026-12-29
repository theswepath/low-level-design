package main

import (
	"fmt"
	"log"
	"strings"
)

func main() {
	invoice := Invoice{[]Item{{"New chain", 4500}, {"Brake pads", 1850}}}
	fmt.Println(InvoicePrinter{}.Print(invoice))

	file := InvoiceFile{}
	saved := file.Write(invoice)
	loaded, err := file.Read(saved)
	if err != nil {
		log.Fatal(err)
	}
	for _, row := range strings.Split(strings.TrimSpace(saved), "\n") {
		fmt.Println("In the file:", row)
	}
	fmt.Println("Read back:", dollars(loaded.Total()))
}
