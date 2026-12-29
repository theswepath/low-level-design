package main

import (
	"reflect"
	"testing"
)

func check(t *testing.T, got, want []string) {
	t.Helper()
	if !reflect.DeepEqual(got, want) {
		t.Fatalf("got %v, want %v", got, want)
	}
}

func Test_sends_through_every_channel_in_order(t *testing.T) {
	s := NewNotificationService(EmailChannel{}, SmsChannel{}, PushChannel{})
	check(t, s.NotifyUser("Ana", "Hi"), []string{"[EMAIL] Ana: Hi", "[SMS] Ana: Hi", "[PUSH] Ana: Hi"})
}

func Test_no_channels_sends_nothing(t *testing.T) {
	check(t, NewNotificationService().NotifyUser("Ana", "Hi"), []string{})
}

func Test_channel_can_be_added_at_runtime(t *testing.T) {
	s := NewNotificationService(EmailChannel{})
	s.AddChannel(SlackChannel{})
	check(t, s.NotifyUser("Ana", "Hi"), []string{"[EMAIL] Ana: Hi", "[SLACK] Ana: Hi"})
}

type faxChannel struct{}

func (faxChannel) Send(user, message string) string { return "[FAX] " + user + ": " + message }

func Test_service_accepts_a_channel_it_has_never_seen(t *testing.T) {
	check(t, NewNotificationService(faxChannel{}).NotifyUser("Ana", "Hi"), []string{"[FAX] Ana: Hi"})
}
