package main

import (
	"slices"
	"strings"
	"testing"
)

const link = " | shop.com/track"

func check(t *testing.T, got, want []string) {
	t.Helper()
	if !slices.Equal(got, want) {
		t.Fatalf("got %v, want %v", got, want)
	}
}

func Test_sends_through_every_channel_in_order(t *testing.T) {
	n := NewNotifier(EmailChannel{}, SmsChannel{}, PushChannel{})
	check(t, n.Send("Ana", "Hi"), []string{"[EMAIL] Ana: Hi" + link, "[SMS] Ana: Hi", "[PUSH] Ana: Hi"})
}

func Test_no_channels_sends_nothing(t *testing.T) {
	check(t, NewNotifier().Send("Ana", "Hi"), []string{})
}

func Test_everyone_with_email_gets_the_new_link(t *testing.T) {
	for _, n := range []*Notifier{NewNotifier(EmailChannel{}), NewNotifier(EmailChannel{}, SmsChannel{})} {
		if got := n.Send("Ana", "Hi")[0]; !strings.HasSuffix(got, link) {
			t.Fatalf("got %q", got)
		}
	}
}

func Test_channel_can_be_added_at_runtime(t *testing.T) {
	n := NewNotifier(SmsChannel{})
	n.Add(SlackChannel{})
	check(t, n.Send("Ana", "Hi"), []string{"[SMS] Ana: Hi", "[SLACK] Ana: Hi"})
}

type faxChannel struct{}

func (faxChannel) Send(user, message string) string { return "[FAX] " + user + ": " + message }

func Test_notifier_accepts_a_channel_it_has_never_seen(t *testing.T) {
	check(t, NewNotifier(faxChannel{}).Send("Ana", "Hi"), []string{"[FAX] Ana: Hi"})
}
