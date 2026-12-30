// Every ticket promises a refund, and one of them can't keep that promise.
import java.util.List;

public class Before {
    public static void main(String[] args) {
        var card = new Card();
        var trip = new Trip(List.of(new FlexTicket(6000), new SaverTicket(2500), new FlexTicket(4000)));
        boolean crashed = false;
        try {
            trip.cancel(card);
        } catch (UnsupportedOperationException e) {
            crashed = true;
            System.out.println("Error: " + e.getMessage());
        }
        System.out.println("Should be back on the card: 10000");
        System.out.println("Really back on the card:    " + card.balance());
        if (!crashed || card.balance() != 6000) throw new IllegalStateException("this version was supposed to go wrong");
    }
}

class Card {
    private int balance;
    void add(int cents) { balance += cents; }
    int balance() { return balance; }
}

// region: ticket
abstract class Ticket {
    final int price;
    Ticket(int price) { this.price = price; }

    // The full price goes back on the card.
    abstract void refundTo(Card card);
}
// endregion

class FlexTicket extends Ticket {
    FlexTicket(int price) { super(price); }
    void refundTo(Card card) { card.add(price); }
}

// region: saver
class SaverTicket extends Ticket {
    SaverTicket(int price) { super(price); }

    void refundTo(Card card) {
        throw new UnsupportedOperationException(
            "no refunds on saver tickets");
    }
}
// endregion

class Trip {
    private final List<Ticket> tickets;
    Trip(List<Ticket> tickets) { this.tickets = List.copyOf(tickets); }

    // region: cancel
    void cancel(Card card) {
        for (Ticket ticket : tickets)
            ticket.refundTo(card);
    }
    // endregion
}
