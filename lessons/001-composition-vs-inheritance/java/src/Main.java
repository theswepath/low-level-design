import java.util.List;

public class Main {
    public static void main(String[] args) {
        // region: main
        var ben = new Notifier(List.of(new EmailChannel()));
        var ana = new Notifier(
            List.of(new EmailChannel(), new SmsChannel()));

        print(ben.send("Ben", "Order shipped"));
        print(ana.send("Ana", "Order shipped"));

        System.out.println("Then we plug in Slack for Ana");
        ana.add(new SlackChannel());
        print(ana.send("Ana", "Order delivered"));
        // endregion
    }

    private static void print(List<String> lines) {
        lines.forEach(System.out::println);
    }
}
