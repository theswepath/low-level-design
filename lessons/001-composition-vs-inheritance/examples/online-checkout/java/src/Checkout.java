/** A checkout HAS a payment method. "CardCheckout" and "GiftCardCheckout" are never needed. */
class Checkout {
    private final String email;
    private PaymentMethod method;

    Checkout(String email, PaymentMethod method) {
        this.email = email;
        this.method = method;
    }

    void payWith(PaymentMethod other) {
        method = other;
    }

    String finish(int cents) {
        if (!method.pay(cents)) return method.name() + " declined";
        return String.format("Paid $%d.%02d with %s, receipt sent to %s", cents / 100, cents % 100, method.name(), email);
    }
}
