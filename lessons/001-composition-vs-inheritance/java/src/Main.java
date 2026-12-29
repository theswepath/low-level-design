import java.util.List;

public class Main {
    public static void main(String[] args) {
        // region: main
        var ana = new NotificationService(
            List.of(new EmailChannel(), new SmsChannel()));
        var ben = new NotificationService(
            List.of(new PushChannel()));

        print(ana.notifyUser("Ana", "Order shipped"));
        print(ben.notifyUser("Ben", "Order shipped"));

        ana.addChannel(new SlackChannel());
        print(ana.notifyUser("Ana", "Order delivered"));
        // endregion
    }

    private static void print(List<String> lines) {
        lines.forEach(System.out::println);
    }
}
