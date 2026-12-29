import java.util.List;

/** Dependency-free tests, so all you need is a JDK. */
public class NotificationTest {
    static int failures = 0;

    static void check(String name, List<String> want, List<String> got) {
        boolean ok = want.equals(got);
        if (!ok) failures++;
        System.out.println((ok ? "PASS " : "FAIL ") + name + (ok ? "" : " want=" + want + " got=" + got));
    }

    public static void main(String[] args) {
        check("sends_through_every_channel_in_order",
            List.of("[EMAIL] Ana: Hi", "[SMS] Ana: Hi", "[PUSH] Ana: Hi"),
            new NotificationService(List.of(new EmailChannel(), new SmsChannel(), new PushChannel()))
                .notifyUser("Ana", "Hi"));

        check("no_channels_sends_nothing",
            List.of(), new NotificationService(List.of()).notifyUser("Ana", "Hi"));

        var service = new NotificationService(List.of(new EmailChannel()));
        service.addChannel(new SlackChannel());
        check("channel_can_be_added_at_runtime",
            List.of("[EMAIL] Ana: Hi", "[SLACK] Ana: Hi"), service.notifyUser("Ana", "Hi"));

        Channel fax = (user, message) -> "[FAX] " + user + ": " + message;
        check("service_accepts_a_channel_it_has_never_seen",
            List.of("[FAX] Ana: Hi"), new NotificationService(List.of(fax)).notifyUser("Ana", "Hi"));

        if (failures > 0) System.exit(1);
    }
}
