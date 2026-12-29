/** Dependency-free tests, so all you need is a JDK. */
public class CheckoutTest {
    static int failures = 0;

    static void check(String name, String want, String got) {
        boolean ok = want.equals(got);
        if (!ok) failures++;
        System.out.println((ok ? "PASS " : "FAIL ") + name + (ok ? "" : " want=" + want + " got=" + got));
    }

    public static void main(String[] args) {
        check("same_checkout_works_with_both_companies",
            "Pie: paid, receipt swift-1 / Pie: paid, receipt penny-1",
            new Checkout(new SwiftPayProcessor()).buy("Pie", "4242", 900) + " / "
                + new Checkout(new PennyPayProcessor()).buy("Pie", "4242", 900));

        check("declined_card_is_not_paid",
            "Pie: card declined / Pie: card declined",
            new Checkout(new SwiftPayProcessor()).buy("Pie", "0000", 900) + " / "
                + new Checkout(new PennyPayProcessor()).buy("Pie", "0000", 900));

        check("penny_pay_gets_dollars_as_text", "24.50 / 9.05",
            PennyPayProcessor.dollars(2450) + " / " + PennyPayProcessor.dollars(905));

        // region: fake
        PaymentProcessor alwaysNo =
            (card, cents) -> new PaymentResult(false, "");

        var shop = new Checkout(alwaysNo);
        String answer = shop.buy("Pie", "4242", 900);
        // endregion
        check("checkout_accepts_a_company_it_has_never_seen", "Pie: card declined", answer);

        if (failures > 0) System.exit(1);
    }
}
