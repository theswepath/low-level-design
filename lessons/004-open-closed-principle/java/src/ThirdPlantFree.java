import java.util.Collections;

/** Buy three plants or more, and the cheapest one is free. */
// region: third
class ThirdPlantFree implements Discount {
    public int centsOff(Cart cart) {
        if (cart.prices().size() < 3) return 0;
        return Collections.min(cart.prices());
    }
}
// endregion
