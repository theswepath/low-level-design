"""One customer, two readers: the support team's screen and the cache."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Customer:
    name: str
    email: str


def hide(email: str) -> str:
    return email[0] + "***" + email[email.index("@"):]


class CustomerText:
    """The version with the bug: the support screen and the cache both use this text."""

    def write(self, c: Customer) -> str:
        return f"{c.name}, {hide(c.email)}"


class SupportScreen:
    """What the support team sees. Change it when the screen should show something else."""

    def show(self, c: Customer) -> str:
        return f"{c.name}, {hide(c.email)}"


class CachedCustomer:
    """The text kept in the cache: how to write it, and how to read it back."""

    def write(self, c: Customer) -> str:
        return f"{c.name}, {c.email}"

    def read(self, text: str) -> Customer:
        return Customer(*text.rsplit(", ", 1))
