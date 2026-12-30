import java.util.List;

public class Main {
    public static void main(String[] args) {
        // region: main
        var theo = new Cart(List.of(6000, 2000), true);
        var ivy = new Cart(List.of(2000, 2000, 2000), false);

        var today = new Checkout(List.of(
            new BigOrder(), new FirstOrder()));

        var nextWeek = new Checkout(List.of(
            new BigOrder(), new FirstOrder(),
            new ThirdPlantFree()));
        // endregion

        System.out.println("With two offers");
        show("Theo", theo, today);
        show("Ivy", ivy, today);
        System.out.println("Then Sam adds a third");
        show("Theo", theo, nextWeek);
        show("Ivy", ivy, nextWeek);
    }

    private static void show(String name, Cart cart, Checkout checkout) {
        System.out.println(name + ": " + dollars(cart.total()) + ", pays " + dollars(checkout.total(cart)));
    }

    private static String dollars(int cents) {
        return String.format("$%d.%02d", cents / 100, cents % 100);
    }
}
