import java.util.List;

public class Main {
    public static void main(String[] args) {
        // region: main
        List<Ticket> tickets = List.of(
            new FlexTicket("Grace", 6000),
            new SaverTicket("Luke", 2500),
            new FlexTicket("Dev", 4000));

        var card = new Card();
        // endregion

        System.out.println("The tickets");
        for (Ticket t : tickets)
            System.out.println(t.rider() + ": " + dollars(t.price()) + ", " + t.terms());

        System.out.println("Grace cancels the trip");
        new Trip(tickets).cancel(card);
        System.out.println("Back on the card: " + dollars(card.balance()));
    }

    private static String dollars(int cents) {
        return String.format("$%d.%02d", cents / 100, cents % 100);
    }
}
