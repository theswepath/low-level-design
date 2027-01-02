package main

// Channel is one way to reach a user.
type Channel interface {
	Send(user, message string) string
}

type EmailChannel struct{}

func (EmailChannel) Send(user, message string) string {
	return "[EMAIL] " + user + ": " + message + " | shop.com/track"
}

type SmsChannel struct{}

func (SmsChannel) Send(user, message string) string { return "[SMS] " + user + ": " + message }

type PushChannel struct{}

func (PushChannel) Send(user, message string) string { return "[PUSH] " + user + ": " + message }

type SlackChannel struct{}

func (SlackChannel) Send(user, message string) string { return "[SLACK] " + user + ": " + message }

// Notifier HAS channels. Go has no class inheritance, so
// composition is the normal way to build this.
type Notifier struct {
	channels []Channel
}

func NewNotifier(channels ...Channel) *Notifier {
	return &Notifier{channels: append([]Channel{}, channels...)}
}

func (n *Notifier) Add(channel Channel) { n.channels = append(n.channels, channel) }

func (n *Notifier) Send(user, message string) []string {
	sent := []string{}
	for _, channel := range n.channels {
		sent = append(sent, channel.Send(user, message))
	}
	return sent
}
