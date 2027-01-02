// region: swift
class SwiftPayProcessor implements PaymentProcessor {
    private final SwiftPay company = new SwiftPay();

    public PaymentResult pay(String card, int cents) {
        SwiftReply reply = company.charge(card, cents);
        return new PaymentResult(reply.status() == 200, reply.message());
    }
}
// endregion
