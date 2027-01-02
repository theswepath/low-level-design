import java.util.Locale;

/** A made-up payment company. Pretend we can't change this code. It counts in cents, and declines card 0000. */
class SwiftPay {
    SwiftReply charge(String card, int cents) {
        if (card.equals("0000")) return new SwiftReply(402, "");
        return new SwiftReply(200, String.format(Locale.US, "charged $%.2f", cents / 100.0));
    }
}
