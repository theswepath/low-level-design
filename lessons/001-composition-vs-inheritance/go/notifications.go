package main

// Channel is one way to reach a user.
type Channel interface {
	Send(user, message string) string
}

type EmailChannel struct{}

func (EmailChannel) Send(user, message string) string { return "[EMAIL] " + user + ": " + message }

type SmsChannel struct{}

func (SmsChannel) Send(user, message string) string { return "[SMS] " + user + ": " + message }

type PushChannel struct{}

func (PushChannel) Send(user, message string) string { return "[PUSH] " + user + ": " + message }

type SlackChannel struct{}

func (SlackChannel) Send(user, message string) string { return "[SLACK] " + user + ": " + message }

// NotificationService HAS channels. Go has no class inheritance, so
// composition is the normal way to build this.
type NotificationService struct {
	channels []Channel
}

func NewNotificationService(channels ...Channel) *NotificationService {
	return &NotificationService{channels: append([]Channel{}, channels...)}
}

func (s *NotificationService) AddChannel(channel Channel) {
	s.channels = append(s.channels, channel)
}

func (s *NotificationService) NotifyUser(user, message string) []string {
	sent := []string{}
	for _, channel := range s.channels {
		sent = append(sent, channel.Send(user, message))
	}
	return sent
}
