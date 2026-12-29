interface PaymentMethod {
    String name();

    boolean pay(int cents);
}
