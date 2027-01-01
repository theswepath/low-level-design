package main

import "fmt"

func main() {
	menu := Api{[]Check{LimitCheck{}}}
	orders := Api{[]Check{LoginCheck{}, LimitCheck{}}}

	fmt.Println("GET /menu, no login:", menu.Handle(Request{"", 1}))
	fmt.Println("GET /orders, no login:", orders.Handle(Request{"", 1}))
	fmt.Println("GET /orders, Ana:", orders.Handle(Request{"Ana", 2}))
	fmt.Println("GET /orders, Ana, call number 500:", orders.Handle(Request{"Ana", 500}))
}
