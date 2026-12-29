// The inheritance version. It works, but every new combination needs a new class.
public class Before {
    public static void main(String[] args) {
        System.out.println(new EmailAndSmsNotifier().send("Ana", "Order shipped"));
    }
}

abstract class Notifier {
    abstract String send(String user, String message);
}

// region: subclasses
class EmailNotifier extends Notifier {
    String send(String user, String message) {
        return "[EMAIL] " + user + ": " + message;
    }
}

class SmsNotifier extends Notifier {
    String send(String user, String message) {
        return "[SMS] " + user + ": " + message;
    }
}
// endregion

// region: combo
// Not legal Java: a class can extend only one class.
// class EmailAndSms extends EmailNotifier, SmsNotifier { }

class EmailAndSmsNotifier extends Notifier {
    String send(String user, String message) {
        return "[EMAIL] " + user + ": " + message
            + "\n[SMS] " + user + ": " + message;
    }
}
// endregion
