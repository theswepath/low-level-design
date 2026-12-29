// region: processor
interface PaymentProcessor {
    PaymentResult pay(String card, int cents);
}
// endregion
