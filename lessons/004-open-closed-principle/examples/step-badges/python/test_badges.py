import unittest

from badges import BadgeBoard, EarlyBird, TenThousand, Walk


class BadgeTest(unittest.TestCase):
    def setUp(self):
        self.board = BadgeBoard([TenThousand(), EarlyBird()])

    def test_short_walk_earns_nothing(self):
        self.assertEqual(self.board.earned_by(Walk(9_999, 7)), "no badges yet")

    def test_long_walk_earns_the_steps_badge(self):
        self.assertEqual(self.board.earned_by(Walk(10_000, 12)), "Ten Thousand")

    def test_one_walk_can_earn_two_badges(self):
        self.assertEqual(self.board.earned_by(Walk(15_000, 5)), "Ten Thousand + Early Bird")
