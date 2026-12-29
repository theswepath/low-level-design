public class Main {
    public static void main(String[] args) {
        var checkout = new Checkout("ana@example.com", new Card(2000));
        System.out.println(checkout.finish(4500));

        checkout.payWith(new GiftCard(5000));
        System.out.println(checkout.finish(4500));
    }
}
