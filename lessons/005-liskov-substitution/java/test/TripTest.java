import java.util.List;

/** Dependency-free tests, so all you need is a JDK. */
public class TripTest {
    static int failures = 0;

    static void check(String name, Object want, Object got) {
        boolean ok = want.equals(got);
        if (!ok) failures++;
        System.out.println((ok ? "PASS " : "FAIL ") + name + (ok ? "" : " want=" + want + " got=" + got));
    }

    /** One check for every refundable ticket, including the ones nobody has written yet. */
    // region: promise
    static boolean keepsItsPromise(Refundable ticket) {
        var card = new Card();
        ticket.refundTo(card);
        return card.balance() == ticket.price();
    }
    // endregion

    /** A kind of ticket that Trip has never heard of. */
    record GroupTicket(String rider, int seats, int each) implements Refundable {
        public int price() { return seats * each; }
        public String terms() { return "money back if you cancel"; }
        public void refundTo(Card card) { card.add(price()); }
    }

    /** It compiles, but it only gives half the money back. */
    record HalfBackTicket(String rider, int price) implements Refundable {
        public String terms() { return "half your money back"; }
        public void refundTo(Card card) { card.add(price / 2); }
    }

    static int cancel(Ticket... tickets) {
        var card = new Card();
        new Trip(List.of(tickets)).cancel(card);
        return card.balance();
    }

    public static void main(String[] args) {
        var grace = new FlexTicket("Grace", 6000);
        var luke = new SaverTicket("Luke", 2500);
        var dev = new FlexTicket("Dev", 4000);
        var club = new GroupTicket("Club", 4, 1500);

        check("flex_ticket_gives_the_full_price_back", true, keepsItsPromise(grace));
        check("saver_ticket_is_never_refundable", List.of(false, 0),
            List.of((Ticket) luke instanceof Refundable, cancel(luke)));
        check("trip_refunds_only_what_was_promised", 10000, cancel(grace, luke, dev));
        check("order_of_the_tickets_does_not_matter", 10000, cancel(luke, dev, grace));
        check("trip_refunds_a_ticket_it_has_never_seen", List.of(true, 6000),
            List.of(keepsItsPromise(club), cancel(luke, club)));
        check("broken_promise_is_caught", false, keepsItsPromise(new HalfBackTicket("Dev", 4000)));
        check("every_ticket_can_say_its_terms", List.of("money back if you cancel", "no refunds"),
            List.of(grace.terms(), luke.terms()));

        if (failures > 0) System.exit(1);
    }
}
