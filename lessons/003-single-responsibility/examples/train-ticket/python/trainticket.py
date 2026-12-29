"""One ticket, read by two very different readers: a person and a gate machine."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Ticket:
    """The facts: where, and when. Not how they look anywhere."""
    city: str
    hour: int
    minute: int


class TicketScreen:
    """For the traveler. Change it when people want a friendlier screen."""

    def show(self, t: Ticket) -> str:
        half = "AM" if t.hour < 12 else "PM"
        return f"To {t.city} at {t.hour % 12 or 12}:{t.minute:02} {half}"


class GateCode:
    """For the gate machine. Change it only when the machine changes."""

    def of(self, t: Ticket) -> str:
        return f"{t.city.upper()}-{t.hour:02}{t.minute:02}"
