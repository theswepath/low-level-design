// region: class
class SwiftPayProcessor implements PaymentProcessor {
    private final SwiftPay swift = new SwiftPay();

    public PaymentResult pay(String card, int cents) {
        SwiftReply reply = swift.charge(card, cents, "USD");
        boolean approved = reply.status() == 200;
        return new PaymentResult(approved, reply.chargeId());
    }
}
// endregion
