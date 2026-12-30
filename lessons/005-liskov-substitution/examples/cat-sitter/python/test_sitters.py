import unittest

from sitters import Brother, Cat, Feeder, Neighbor

ALL = [Neighbor("Joy"), Brother("Andre"), Feeder("Feeder")]


class SitterTest(unittest.TestCase):
    def test_every_sitter_leaves_a_full_bowl(self):
        for sitter in ALL:
            cat = Cat()
            sitter.visit(cat)
            self.assertEqual(cat.bowl, 100)

    def test_doing_more_is_fine(self):
        cat = Cat()
        Brother("Andre").visit(cat)
        self.assertEqual((cat.bowl, cat.treats), (100, 1))

    def test_week_away_never_leaves_the_cat_hungry(self):
        cat = Cat()
        for day in range(7):
            ALL[day % len(ALL)].visit(cat)
            self.assertEqual(cat.bowl, 100)
            cat.eat()


if __name__ == "__main__":
    unittest.main()
