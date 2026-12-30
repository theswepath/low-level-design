"""What the text in a saved file looks like: how to write it, and how to read it back."""
from invoice import Invoice, Item


class InvoiceFile:
    def write(self, invoice: Invoice) -> str:
        return "".join(f"{i.name}: {i.cents}\n" for i in invoice.items)

    def read(self, text: str) -> Invoice:
        items = []
        for row in text.splitlines():
            name, cents = row.rsplit(": ", 1)  # the last one, because a name can have a colon too
            items.append(Item(name, int(cents)))
        return Invoice(items)
