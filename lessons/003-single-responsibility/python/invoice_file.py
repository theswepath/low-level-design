"""The text in a saved file: how to write it, and how to read it back. Change this when the file format changes."""
from invoice import Invoice, Item


class InvoiceFile:
    def write(self, invoice: Invoice) -> str:
        return "".join(f"{i.name}: {self._plain(i.cents)}\n" for i in invoice.items)

    def _plain(self, cents: int) -> str:
        return f"{cents / 100:.2f}"

    def read(self, text: str) -> Invoice:
        items = []
        for row in text.splitlines():
            name, dollars = row.rsplit(": ", 1)  # the last one, because a name can have a colon too
            items.append(Item(name, round(float(dollars) * 100)))
        return Invoice(items)
