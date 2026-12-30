import unittest

from passwords import HasNumber, LongEnough, NoSpaces, SignUpForm


class SignUpTest(unittest.TestCase):
    def setUp(self):
        self.form = SignUpForm([LongEnough(), HasNumber(), NoSpaces()])

    def test_good_password_has_nothing_to_fix(self):
        self.assertEqual(self.form.check("bluebird9"), "looks good")

    def test_short_password_is_told_so(self):
        self.assertEqual(self.form.check("bird9"), "make it 8 or longer")

    def test_every_broken_rule_is_listed(self):
        self.assertEqual(self.form.check("a b"), "make it 8 or longer; add a number; leave out the spaces")
