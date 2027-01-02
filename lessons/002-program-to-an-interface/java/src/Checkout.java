/** Knows the promise, and never names a payment company. */
// region: checkout
class Checkout {
    private final PaymentProcessor processor;

    Checkout(PaymentProcessor processor) {
        this.processor = processor;
    }

    String buy(String item, String card, int cents) {
        PaymentResult result = processor.pay(card, cents);
        if (!result.approved()) return item + ": card declined";
        return item + ": " + result.message();
    }
}
// endregion
