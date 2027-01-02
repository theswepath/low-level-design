import java.util.Locale;

/** Another made-up company. It counts in dollars. */
class PennyPay {
    PennyReply charge(String card, double dollars) {
        if (card.equals("0000")) return new PennyReply(false, "");
        return new PennyReply(true, String.format(Locale.US, "charged $%.2f", dollars));
    }
}
