import java.util.List;

/** Dependency-free tests, so all you need is a JDK. */
public class CheckoutTest {
    static int failures = 0;

    static void check(String name, Object want, Object got) {
        boolean ok = want.equals(got);
        if (!ok) failures++;
        System.out.println((ok ? "PASS " : "FAIL ") + name + (ok ? "" : " want=" + want + " got=" + got));
    }

    static Cart cart(boolean firstOrder, Integer... prices) {
        return new Cart(List.of(prices), firstOrder);
    }

    public static void main(String[] args) {
        var two = new Checkout(List.of(new BigOrder(), new FirstOrder()));
        var three = new Checkout(List.of(new BigOrder(), new FirstOrder(), new ThirdPlantFree()));

        check("small_order_pays_full_price", 4999, two.total(cart(false, 4999)));
        check("big_order_gets_ten_percent_off", 4500, two.total(cart(false, 5000)));
        check("first_order_gets_five_dollars_off", 1500, two.total(cart(true, 2000)));

        check("third_plant_free_picks_the_cheapest", List.of(900, 0), List.of(
            new ThirdPlantFree().centsOff(cart(false, 3000, 900, 1500)),
            new ThirdPlantFree().centsOff(cart(false, 3000, 900))));

        // The order of the list must not matter.
        var flipped = new Checkout(List.of(new FirstOrder(), new BigOrder()));
        var theo = cart(true, 6000, 2000);
        check("customer_gets_the_best_offer", List.of(7200, 7200), List.of(two.total(theo), flipped.total(theo)));

        check("new_offer_leaves_old_totals_alone", two.total(theo), three.total(theo));
        check("nobody_pays_less_than_zero", 0, two.total(cart(true, 300)));

        if (failures > 0) System.exit(1);
    }
}
