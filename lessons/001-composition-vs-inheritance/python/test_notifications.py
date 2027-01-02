import unittest

from notifications import EmailChannel, Notifier, PushChannel, SlackChannel, SmsChannel

LINK = " | shop.com/track"


class NotifierTest(unittest.TestCase):
    def test_sends_through_every_channel_in_order(self):
        notifier = Notifier([EmailChannel(), SmsChannel(), PushChannel()])
        self.assertEqual(notifier.send("Ana", "Hi"), ["[EMAIL] Ana: Hi" + LINK, "[SMS] Ana: Hi", "[PUSH] Ana: Hi"])

    def test_no_channels_sends_nothing(self):
        self.assertEqual(Notifier([]).send("Ana", "Hi"), [])

    def test_everyone_with_email_gets_the_new_link(self):
        self.assertTrue(Notifier([EmailChannel()]).send("Ben", "Hi")[0].endswith(LINK))
        self.assertTrue(Notifier([EmailChannel(), SmsChannel()]).send("Ana", "Hi")[0].endswith(LINK))

    def test_channel_can_be_added_at_runtime(self):
        notifier = Notifier([SmsChannel()])
        notifier.add(SlackChannel())
        self.assertEqual(notifier.send("Ana", "Hi"), ["[SMS] Ana: Hi", "[SLACK] Ana: Hi"])

    def test_notifier_accepts_a_channel_it_has_never_seen(self):
        class FaxChannel:
            def send(self, user, message):
                return f"[FAX] {user}: {message}"

        self.assertEqual(Notifier([FaxChannel()]).send("Ana", "Hi"), ["[FAX] Ana: Hi"])


if __name__ == "__main__":
    unittest.main()
