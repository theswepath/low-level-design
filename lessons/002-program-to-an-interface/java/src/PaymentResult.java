/** The answer in the checkout's own words. No company's status codes in here. */
record PaymentResult(boolean approved, String message) { }
