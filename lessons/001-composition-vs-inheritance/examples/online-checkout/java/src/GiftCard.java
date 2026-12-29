class GiftCard implements PaymentMethod {
    private int balanceCents;

    GiftCard(int balanceCents) { this.balanceCents = balanceCents; }

    public String name() { return "gift card"; }

    public boolean pay(int cents) {
        if (cents > balanceCents) return false;
        balanceCents -= cents;
        return true;
    }
}
