import unittest

from trainticket import GateCode, Ticket, TicketScreen


class TicketTest(unittest.TestCase):
    def test_screen_shows_a_friendly_time(self):
        self.assertEqual(TicketScreen().show(Ticket("York", 9, 30)), "To York at 9:30 AM")

    def test_noon_and_midnight_read_correctly(self):
        self.assertEqual(TicketScreen().show(Ticket("York", 12, 0)), "To York at 12:00 PM")
        self.assertEqual(TicketScreen().show(Ticket("York", 0, 15)), "To York at 12:15 AM")

    def test_gate_code_keeps_the_24_hour_time(self):
        self.assertEqual(GateCode().of(Ticket("York", 9, 30)), "YORK-0930")
