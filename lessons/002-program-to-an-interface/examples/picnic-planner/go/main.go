package main

import "fmt"

func main() {
	fmt.Println(PicnicPlanner{PhoneApp{}}.Plan("Saturday"))
	fmt.Println(PicnicPlanner{GrandpasKnee{Aches: true}}.Plan("Saturday"))
}
