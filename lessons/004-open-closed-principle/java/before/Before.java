// Every offer lives inside one method. A gift for new customers makes one of them pay more.
import java.util.List;

public class Before {
    public static void main(String[] args) {
        var theo = new Cart(List.of(6000, 2000), true);
        int before = new OldCheckout().total(theo);
        int after = new Checkout().total(theo);
        System.out.println("Before Sam's gift: " + before);
        System.out.println("After Sam's gift:  " + after);
        if (after <= before) throw new IllegalStateException("this version was supposed to go wrong");
    }
}

record Cart(List<Integer> prices, boolean firstOrder) {
    int total() { return prices.stream().mapToInt(Integer::intValue).sum(); }
}

/** The checkout before Sam's idea: ten percent off big orders. */
class OldCheckout {
    int total(Cart cart) {
        int total = cart.total();
        if (total >= 5000)
            return total - total / 10;
        return total;
    }
}

class Checkout {
    // region: chain
    int total(Cart cart) {
        int total = cart.total();

        if (cart.firstOrder())
            return total - 500;

        if (total >= 5000)
            return total - total / 10;

        return total;
    }
    // endregion
}
