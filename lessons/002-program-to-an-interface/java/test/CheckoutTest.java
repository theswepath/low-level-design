import java.util.List;

/** Dependency-free tests, so all you need is a JDK. */
public class CheckoutTest {
    static int failures = 0;

    static void check(String name, Object want, Object got) {
        boolean ok = want.equals(got);
        if (!ok) failures++;
        System.out.println((ok ? "PASS " : "FAIL ") + name + (ok ? "" : " want=" + want + " got=" + got));
    }

    public static void main(String[] args) {
        List<PaymentProcessor> both = List.of(new SwiftPayProcessor(), new PennyPayProcessor());

        check("both_companies_charge_the_right_price", List.of("Pie: charged $9.05", "Pie: charged $9.05"),
            both.stream().map(p -> new Checkout(p).buy("Pie", "4242", 905)).toList());

        check("declined_card_is_not_charged", List.of("Pie: card declined", "Pie: card declined"),
            both.stream().map(p -> new Checkout(p).buy("Pie", "0000", 905)).toList());

        check("penny_pay_is_asked_in_dollars", "charged $24.50", new PennyPayProcessor().pay("4242", 2450).message());

        // region: fake
        PaymentProcessor alwaysNo =
            (card, cents) -> new PaymentResult(false, "");

        var shop = new Checkout(alwaysNo);
        String answer = shop.buy("Pie", "4242", 905);
        // endregion
        check("checkout_accepts_a_company_it_has_never_seen", "Pie: card declined", answer);

        if (failures > 0) System.exit(1);
    }
}
