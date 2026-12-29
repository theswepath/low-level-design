package main

import "fmt"

func main() {
	oatMilk, extraShot, honey := Extra{"oat milk", 70}, Extra{"extra shot", 80}, Extra{"honey", 30}

	fmt.Println(Drink{"Latte", 400, nil}.Label())
	fmt.Println(Drink{"Latte", 400, []Extra{oatMilk, extraShot}}.Label())
	fmt.Println(Drink{"Tea", 300, []Extra{honey}}.Label())
}
