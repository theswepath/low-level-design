/** A ticket that promises one thing more. */
// region: refundable
interface Refundable extends Ticket {
    // The full price goes back on the card.
    void refundTo(Card card);
}
// endregion
