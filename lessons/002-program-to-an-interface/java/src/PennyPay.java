/** Another made-up company, with different words for the same job. It declines card 0000. */
class PennyPay {
    private int payments = 0;

    PennyAnswer send(String card, String dollars) {
        if (card.equals("0000")) return new PennyAnswer(false, "");
        payments++;
        return new PennyAnswer(true, "penny-" + payments);
    }
}
