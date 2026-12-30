/** The card the trip was paid with. It counts what has come back, in whole cents. */
class Card {
    private int balance;

    void add(int cents) { balance += cents; }
    int balance() { return balance; }
}
