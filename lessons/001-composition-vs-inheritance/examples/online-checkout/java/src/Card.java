/** Pretend card: approves up to a limit. A real one would call a payment provider. */
record Card(int limitCents) implements PaymentMethod {
    public String name() { return "Card"; }

    public boolean pay(int cents) { return cents <= limitCents; }
}
