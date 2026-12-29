/** A made-up payment company. Pretend we can't change this code. It declines card 0000. */
class SwiftPay {
    private int charges = 0;

    SwiftReply charge(String card, int cents, String currency) {
        if (card.equals("0000")) return new SwiftReply(402, "");
        charges++;
        return new SwiftReply(200, "swift-" + charges);
    }
}
