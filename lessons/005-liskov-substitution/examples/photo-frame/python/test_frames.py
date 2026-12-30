import unittest

from frames import Frame, SquareFrame, glass


class FrameTest(unittest.TestCase):
    def test_wider_frame_keeps_its_height(self):
        self.assertEqual(Frame(30, 20).with_width(45), Frame(45, 20))

    def test_square_changes_both_sides(self):
        bigger = SquareFrame(20).with_side(25)
        self.assertEqual((bigger.width, bigger.height), (25, 25))

    def test_glass_works_for_every_shape(self):
        self.assertEqual(sum(glass(s) for s in (Frame(30, 20), SquareFrame(20))), 1000)


if __name__ == "__main__":
    unittest.main()
