package main

import "fmt"

func main() {
	days := []string{"Monday", "Tuesday", "Wednesday"}
	sitters := []Sitter{Neighbor("Joy"), Brother("Andre"), Feeder("Feeder")}
	for i, s := range sitters {
		cat := &Cat{}
		s.Visit(cat)
		fmt.Printf("%s: %s came, bowl at %d, treats %d\n", days[i], s.Name(), cat.Bowl, cat.Treats)
	}
}
