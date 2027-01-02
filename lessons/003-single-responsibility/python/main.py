from invoice import Invoice, Item
from invoice_file import InvoiceFile
from invoice_printer import InvoicePrinter, pretty

school = Invoice([Item("Piano repair", 125000), Item("Tuning", 9500)])

page = InvoicePrinter().print(school)

file = InvoiceFile()
saved = file.write(school)
loaded = file.read(saved)

for row in page.splitlines():
    print("Paper |", row)
for row in saved.splitlines():
    print("File  |", row)
print(f"Loaded back: ${pretty(loaded.total())}")
