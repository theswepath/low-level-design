import java.util.List;

/** Dependency-free tests, so all you need is a JDK. */
public class NotifierTest {
    static final String LINK = " | shop.com/track";
    static int failures = 0;

    static void check(String name, Object want, Object got) {
        boolean ok = want.equals(got);
        if (!ok) failures++;
        System.out.println((ok ? "PASS " : "FAIL ") + name + (ok ? "" : " want=" + want + " got=" + got));
    }

    public static void main(String[] args) {
        check("sends_through_every_channel_in_order",
            List.of("[EMAIL] Ana: Hi" + LINK, "[SMS] Ana: Hi", "[PUSH] Ana: Hi"),
            new Notifier(List.of(new EmailChannel(), new SmsChannel(), new PushChannel())).send("Ana", "Hi"));

        check("no_channels_sends_nothing", List.of(), new Notifier(List.of()).send("Ana", "Hi"));

        // The bug in Before.java: one of these two used to get the old link.
        check("everyone_with_email_gets_the_new_link", List.of(true, true), List.of(
            new Notifier(List.of(new EmailChannel())).send("Ben", "Hi").get(0).endsWith(LINK),
            new Notifier(List.of(new EmailChannel(), new SmsChannel())).send("Ana", "Hi").get(0).endsWith(LINK)));

        var notifier = new Notifier(List.of(new SmsChannel()));
        notifier.add(new SlackChannel());
        check("channel_can_be_added_at_runtime",
            List.of("[SMS] Ana: Hi", "[SLACK] Ana: Hi"), notifier.send("Ana", "Hi"));

        Channel fax = (user, message) -> "[FAX] " + user + ": " + message;
        check("notifier_accepts_a_channel_it_has_never_seen",
            List.of("[FAX] Ana: Hi"), new Notifier(List.of(fax)).send("Ana", "Hi"));

        if (failures > 0) System.exit(1);
    }
}
