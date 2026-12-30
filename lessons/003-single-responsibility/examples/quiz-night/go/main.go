package main

import "fmt"

func main() {
	owls := Score{"Owls", []int{8, 6, 7}}
	fmt.Println(QuizHost{}.Announce(owls))
	fmt.Println(ScoreSheet{}.Row(owls))
}
