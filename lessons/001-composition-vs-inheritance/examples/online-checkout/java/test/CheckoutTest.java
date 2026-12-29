public class CheckoutTest {
    static int failures = 0;

    static void check(String name, Object want, Object got) {
        boolean ok = want.equals(got);
        if (!ok) failures++;
        System.out.println((ok ? "PASS " : "FAIL ") + name + (ok ? "" : " want=" + want + " got=" + got));
    }

    public static void main(String[] args) {
        check("pays_with_the_chosen_method", "Paid $5.00 with Card, receipt sent to a@example.com",
            new Checkout("a@example.com", new Card(1000)).finish(500));
        var checkout = new Checkout("a@example.com", new GiftCard(100));
        check("failed_payment_sends_no_receipt", "gift card declined", checkout.finish(500));
        checkout.payWith(new Card(1000));
        check("method_can_change_before_paying", "Paid $5.00 with Card, receipt sent to a@example.com",
            checkout.finish(500));
        if (failures > 0) System.exit(1);
    }
}
