import unittest

from notifications import EmailChannel, NotificationService, PushChannel, SlackChannel, SmsChannel


class NotificationTest(unittest.TestCase):
    def test_sends_through_every_channel_in_order(self):
        service = NotificationService([EmailChannel(), SmsChannel(), PushChannel()])
        self.assertEqual(service.notify_user("Ana", "Hi"),
                         ["[EMAIL] Ana: Hi", "[SMS] Ana: Hi", "[PUSH] Ana: Hi"])

    def test_no_channels_sends_nothing(self):
        self.assertEqual(NotificationService([]).notify_user("Ana", "Hi"), [])

    def test_channel_can_be_added_at_runtime(self):
        service = NotificationService([EmailChannel()])
        service.add_channel(SlackChannel())
        self.assertEqual(service.notify_user("Ana", "Hi"), ["[EMAIL] Ana: Hi", "[SLACK] Ana: Hi"])

    def test_service_accepts_a_channel_it_has_never_seen(self):
        class FaxChannel:
            def send(self, user, message):
                return f"[FAX] {user}: {message}"

        self.assertEqual(NotificationService([FaxChannel()]).notify_user("Ana", "Hi"), ["[FAX] Ana: Hi"])


if __name__ == "__main__":
    unittest.main()
