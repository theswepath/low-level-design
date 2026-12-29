package main

import "fmt"

func main() {
	photos := []string{"beach.jpg", "dog.jpg", "birthday.jpg"}
	fmt.Println(PhotoBackup{&MemoryCard{2}}.Run(photos))
	fmt.Println(PhotoBackup{CloudFolder{}}.Run(photos))
}
