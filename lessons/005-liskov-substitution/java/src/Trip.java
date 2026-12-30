import java.util.List;

/** Some tickets, bought together. Cancelling refunds each ticket that promised a refund. */
class Trip {
    private final List<Ticket> tickets;

    Trip(List<Ticket> tickets) {
        this.tickets = List.copyOf(tickets);
    }

    // region: cancel
    void cancel(Card card) {
        for (Ticket ticket : tickets)
            if (ticket instanceof Refundable r)
                r.refundTo(card);
    }
    // endregion
}
