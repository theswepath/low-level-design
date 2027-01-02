"""The page a customer reads. Change this when the paper should look different."""
from invoice import Invoice


class InvoicePrinter:
    def print(self, invoice: Invoice) -> str:
        rows = [f"{i.name}  ${pretty(i.cents)}" for i in invoice.items]
        return "\n".join([*rows, f"Total  ${pretty(invoice.total())}"])


def pretty(cents: int) -> str:
    return f"{cents / 100:,.2f}"
