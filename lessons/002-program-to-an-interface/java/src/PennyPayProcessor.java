// region: penny
class PennyPayProcessor implements PaymentProcessor {
    private final PennyPay company = new PennyPay();

    public PaymentResult pay(String card, int cents) {
        double dollars = cents / 100.0;
        PennyReply reply = company.charge(card, dollars);
        return new PaymentResult(reply.ok(), reply.message());
    }
}
// endregion
