package main

import (
	"fmt"
	"strings"
)

func main() {
	ben := NewNotifier(EmailChannel{})
	ana := NewNotifier(EmailChannel{}, SmsChannel{})

	show := func(lines []string) { fmt.Println(strings.Join(lines, "\n")) }
	show(ben.Send("Ben", "Order shipped"))
	show(ana.Send("Ana", "Order shipped"))

	fmt.Println("Then we plug in Slack for Ana")
	ana.Add(SlackChannel{})
	show(ana.Send("Ana", "Order delivered"))
}
