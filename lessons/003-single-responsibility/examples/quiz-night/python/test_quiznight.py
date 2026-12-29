import unittest

from quiznight import QuizHost, Score, ScoreSheet


class QuizTest(unittest.TestCase):
    def setUp(self):
        self.cats = Score("Cats", [5, 0, 9])

    def test_score_adds_up_the_rounds(self):
        self.assertEqual(self.cats.total(), 14)

    def test_host_reads_out_a_friendly_line(self):
        self.assertEqual(QuizHost().announce(self.cats), "The Cats have 14 points. Well played!")

    def test_score_sheet_keeps_every_round(self):
        self.assertEqual(ScoreSheet().row(self.cats), "Cats;5;0;9")
