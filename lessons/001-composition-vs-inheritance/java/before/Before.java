// The inheritance version. The shop moved to shop.com, and the link was fixed in EmailNotifier.
// EmailAndSms holds a pasted copy of that code, so its customers still get the old link.
public class Before {
    public static void main(String[] args) {
        System.out.println(new EmailNotifier().send("Ben", "Order shipped"));
        System.out.println(new EmailAndSms().send("Ana", "Order shipped"));
    }
}

abstract class Notifier {
    abstract String send(String user, String message);
}

// region: email
class EmailNotifier extends Notifier {
    String send(String user, String message) {
        return "[EMAIL] " + user + ": " + message
            + " | shop.com/track";
    }
}
// endregion

class SmsNotifier extends Notifier {
    String send(String user, String message) {
        return "[SMS] " + user + ": " + message;
    }
}

// Java doesn't allow "extends EmailNotifier, SmsNotifier": a class has only one parent.
// region: both
class EmailAndSms extends Notifier {
    String send(String user, String message) {
        return "[EMAIL] " + user + ": " + message
            + " | old-shop.com/track"
            + "\n[SMS] " + user + ": " + message;
    }
}
// endregion
