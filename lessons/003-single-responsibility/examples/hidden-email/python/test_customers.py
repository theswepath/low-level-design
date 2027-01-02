import unittest

from customers import CachedCustomer, Customer, CustomerText, SupportScreen

OMAR = Customer("Diaz, Omar", "omar@example.com")


class CustomerTest(unittest.TestCase):
    def test_one_text_for_both_loses_the_email(self):
        self.assertEqual(CachedCustomer().read(CustomerText().write(OMAR)).email, "o***@example.com")

    def test_support_screen_hides_the_email(self):
        self.assertEqual(SupportScreen().show(OMAR), "Diaz, Omar, o***@example.com")

    def test_cache_keeps_the_real_email(self):
        cached = CachedCustomer()
        self.assertEqual(cached.read(cached.write(OMAR)), OMAR)


if __name__ == "__main__":
    unittest.main()
