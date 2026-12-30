/** Costs more, and you get your money back if you cancel. */
// region: flex
record FlexTicket(String rider, int price) implements Refundable {
    public String terms() { return "money back if you cancel"; }

    public void refundTo(Card card) { card.add(price); }
}
// endregion
