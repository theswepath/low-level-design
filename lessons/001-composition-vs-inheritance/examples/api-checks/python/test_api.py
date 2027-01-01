import unittest

from api import Api, LimitCheck, LoginCheck, Request

STRANGER = Request("", 500)


class ApiTest(unittest.TestCase):
    def test_stops_at_the_first_check_that_says_no(self):
        self.assertEqual(Api([LoginCheck(), LimitCheck()]).handle(STRANGER), 401)
        self.assertEqual(Api([LimitCheck(), LoginCheck()]).handle(STRANGER), 429)

    def test_no_checks_lets_everyone_in(self):
        self.assertEqual(Api([]).handle(STRANGER), 200)

    def test_public_page_skips_the_login_check(self):
        self.assertEqual(Api([LimitCheck()]).handle(Request("", 1)), 200)

    def test_api_accepts_a_check_it_has_never_seen(self):
        class Closed:
            def status(self, request):
                return 503

        self.assertEqual(Api([Closed()]).handle(Request("Ana", 1)), 503)


if __name__ == "__main__":
    unittest.main()
