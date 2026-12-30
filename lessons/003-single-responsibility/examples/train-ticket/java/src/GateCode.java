import java.util.Locale;

/** For the gate machine. Change it only when the machine changes. */
class GateCode {
    String of(Ticket t) {
        return String.format("%s-%02d%02d", t.city().toUpperCase(Locale.ROOT), t.hour(), t.minute());
    }
}
