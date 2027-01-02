/** What the checkout needs, in its own words. */
// region: promise
interface PaymentProcessor {
    // The price is always in cents.
    PaymentResult pay(String card, int cents);
}
// endregion
