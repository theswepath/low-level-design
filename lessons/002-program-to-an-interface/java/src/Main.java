public class Main {
    public static void main(String[] args) {
        // region: main
        print("Through SwiftPay");
        var shop = new Checkout(new SwiftPayProcessor());
        print(shop.buy("Lemon cake", "4242", 2450));

        print("After the swap to PennyPay");
        shop = new Checkout(new PennyPayProcessor());
        print(shop.buy("Lemon cake", "4242", 2450));
        print(shop.buy("Birthday cake", "0000", 3900));
        // endregion
    }

    private static void print(String line) {
        System.out.println(line);
    }
}
