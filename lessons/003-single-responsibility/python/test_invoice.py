import unittest

from invoice import Invoice, Item
from invoice_file import InvoiceFile
from invoice_printer import InvoicePrinter


class InvoiceTest(unittest.TestCase):
    def setUp(self):
        self.invoice = Invoice([Item("Bell", 905), Item("Tire", 3000)])
        self.file = InvoiceFile()

    def test_total_adds_up_the_items(self):
        self.assertEqual(self.invoice.total(), 3905)

    def test_paper_shows_dollars_and_a_total(self):
        self.assertEqual(InvoicePrinter().print(self.invoice), "Bell: $9.05\nTire: $30.00\nTotal: $39.05")

    def test_file_keeps_plain_cents(self):
        self.assertEqual(self.file.write(self.invoice), "Bell: 905\nTire: 3000\n")

    def test_saved_invoice_comes_back_the_same(self):
        self.assertEqual(self.file.read(self.file.write(self.invoice)).items, self.invoice.items)

    def test_name_with_a_colon_survives_saving(self):
        odd = Invoice([Item("Wheel: front", 6000)])
        self.assertEqual(self.file.read(self.file.write(odd)).items, odd.items)


if __name__ == "__main__":
    unittest.main()
