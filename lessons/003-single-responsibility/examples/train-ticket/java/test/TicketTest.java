public class TicketTest {
    static int failures = 0;

    static void check(String name, Object want, Object got) {
        boolean ok = want.equals(got);
        if (!ok) failures++;
        System.out.println((ok ? "PASS " : "FAIL ") + name + (ok ? "" : " want=" + want + " got=" + got));
    }

    public static void main(String[] args) {
        var screen = new TicketScreen();
        check("screen_shows_a_friendly_time", "To York at 9:30 AM", screen.show(new Ticket("York", 9, 30)));
        check("noon_and_midnight_read_correctly", "To York at 12:00 PM / To York at 12:15 AM",
            screen.show(new Ticket("York", 12, 0)) + " / " + screen.show(new Ticket("York", 0, 15)));
        check("gate_code_keeps_the_24_hour_time", "YORK-0930", new GateCode().of(new Ticket("York", 9, 30)));
        if (failures > 0) System.exit(1);
    }
}
