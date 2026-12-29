// The version tied to one company. It works, but changing company means rewriting the checkout.
public class Before {
    public static void main(String[] args) {
        System.out.println(new Checkout().buy("Lemon cake", "4242", 2450));
    }
}

// region: checkout
class Checkout {
    private final SwiftPay swift = new SwiftPay();

    String buy(String item, String card, int cents) {
        SwiftReply reply = swift.charge(card, cents, "USD");
        if (reply.status() != 200) {
            return item + ": card declined";
        }
        return item + ": paid, receipt " + reply.chargeId();
    }
}
// endregion

// SwiftPay is made up. A real payment company would give you code like this to call.
record SwiftReply(int status, String chargeId) { }

class SwiftPay {
    private int charges = 0;

    SwiftReply charge(String card, int cents, String currency) {
        if (card.equals("0000")) return new SwiftReply(402, "");
        charges++;
        return new SwiftReply(200, "swift-" + charges);
    }
}
