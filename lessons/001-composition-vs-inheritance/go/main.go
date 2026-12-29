package main

import (
	"fmt"
	"strings"
)

func main() {
	ana := NewNotificationService(EmailChannel{}, SmsChannel{})
	ben := NewNotificationService(PushChannel{})

	print := func(lines []string) { fmt.Println(strings.Join(lines, "\n")) }
	print(ana.NotifyUser("Ana", "Order shipped"))
	print(ben.NotifyUser("Ben", "Order shipped"))

	ana.AddChannel(SlackChannel{})
	print(ana.NotifyUser("Ana", "Order delivered"))
}
