// The checkout is tied to one payment company. Somebody swapped the company, fixed what the compiler
// complained about, and a $24.50 cake now costs $2450. Java turns an int into a double without a word.
import java.util.Locale;

public class Before {
    public static void main(String[] args) {
        System.out.println("Through SwiftPay");
        System.out.println(new OldCheckout().buy("Lemon cake", "4242", 2450));
        System.out.println("After the swap to PennyPay");
        System.out.println(new Checkout().buy("Lemon cake", "4242", 2450));
    }
}

// region: old
class OldCheckout {
    private final SwiftPay company = new SwiftPay();

    String buy(String item, String card, int cents) {
        SwiftReply reply = company.charge(card, cents);
        if (reply.status() != 200) return item + ": card declined";
        return item + ": " + reply.message();
    }
}
// endregion

// region: swapped
class Checkout {
    private final PennyPay company = new PennyPay();

    String buy(String item, String card, int cents) {
        PennyReply reply = company.charge(card, cents);
        if (!reply.ok()) return item + ": card declined";
        return item + ": " + reply.message();
    }
}
// endregion

record SwiftReply(int status, String message) { }

record PennyReply(boolean ok, String message) { }

/** A made-up payment company. Pretend we can't change this code. It counts in cents. */
class SwiftPay {
    SwiftReply charge(String card, int cents) {
        int status = card.equals("0000") ? 402 : 200;
        return new SwiftReply(status, "charged " + Money.show(cents / 100.0));
    }
}

/** Another made-up company. It counts in dollars. */
// region: penny
class PennyPay {
    PennyReply charge(String card, double dollars) {
        boolean ok = !card.equals("0000");
        String message = "charged " + Money.show(dollars);
        return new PennyReply(ok, message);
    }
}
// endregion

class Money {
    static String show(double dollars) { return String.format(Locale.US, "$%.2f", dollars); }
}
