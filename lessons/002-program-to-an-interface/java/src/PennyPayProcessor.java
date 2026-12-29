// region: class
class PennyPayProcessor implements PaymentProcessor {
    private final PennyPay penny = new PennyPay();

    public PaymentResult pay(String card, int cents) {
        PennyAnswer answer = penny.send(card, dollars(cents));
        return new PaymentResult(answer.ok(), answer.reference());
    }
    // endregion

    /** 2450 cents becomes "24.50". Whole numbers all the way, so no rounding surprises. */
    static String dollars(int cents) {
        return String.format("%d.%02d", cents / 100, cents % 100);
    }
}
