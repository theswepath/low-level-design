"""How an invoice looks on paper. Change this file when customers want a nicer page."""
from invoice import Invoice


class InvoicePrinter:
    def print(self, invoice: Invoice) -> str:
        page = "".join(f"{i.name}: {dollars(i.cents)}\n" for i in invoice.items)
        return page + f"Total: {dollars(invoice.total())}"


def dollars(cents: int) -> str:
    """1850 cents becomes "$18.50"."""
    return f"${cents // 100}.{cents % 100:02}"
