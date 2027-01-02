import unittest

from invoice import Invoice, Item
from invoice_file import InvoiceFile
from invoice_printer import InvoicePrinter

BIG = Invoice([Item("Grand piano", 123456789), Item("Stool", 100000), Item("Felt", 99905)])


class InvoiceTest(unittest.TestCase):
    def setUp(self):
        self.file = InvoiceFile()

    def test_total_adds_up_the_items(self):
        self.assertEqual(BIG.total(), 123656694)

    def test_paper_puts_a_comma_in_big_prices(self):
        self.assertEqual(InvoicePrinter().print(BIG),
                         "Grand piano  $1,234,567.89\nStool  $1,000.00\nFelt  $999.05\nTotal  $1,236,566.94")

    def test_file_never_has_a_comma_in_a_price(self):
        self.assertEqual(self.file.write(BIG), "Grand piano: 1234567.89\nStool: 1000.00\nFelt: 999.05\n")

    def test_big_invoice_loads_back_the_same(self):
        self.assertEqual(self.file.read(self.file.write(BIG)).items, BIG.items)

    def test_file_saved_before_the_split_still_loads(self):
        self.assertEqual(self.file.read("Tuning: 95.00\n").items, (Item("Tuning", 9500),))

    def test_name_with_a_colon_survives_saving(self):
        colon = Invoice([Item("Visit: evening", 4005)])
        self.assertEqual(self.file.read(self.file.write(colon)).items, colon.items)


if __name__ == "__main__":
    unittest.main()
