import java.util.List;

/** Knows the shop's rule: each customer gets the one offer that saves them the most. */
// region: checkout
class Checkout {
    private final List<Discount> discounts;

    Checkout(List<Discount> discounts) {
        this.discounts = List.copyOf(discounts);
    }

    int total(Cart cart) {
        int off = 0;
        for (Discount d : discounts)
            off = Math.max(off, d.centsOff(cart));
        return Math.max(0, cart.total() - off);
    }
}
// endregion
