from invoice import Invoice, Item
from invoice_file import InvoiceFile
from invoice_printer import InvoicePrinter, dollars

invoice = Invoice([Item("New chain", 4500), Item("Brake pads", 1850)])
print(InvoicePrinter().print(invoice))

file = InvoiceFile()
saved = file.write(invoice)
loaded = file.read(saved)
for row in saved.splitlines():
    print("In the file:", row)
print("Read back:", dollars(loaded.total()))
