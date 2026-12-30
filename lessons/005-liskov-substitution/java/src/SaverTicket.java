/** Cheap, and honest about it: it never says it can be refunded. */
// region: saver
record SaverTicket(String rider, int price) implements Ticket {
    public String terms() { return "no refunds"; }
}
// endregion
