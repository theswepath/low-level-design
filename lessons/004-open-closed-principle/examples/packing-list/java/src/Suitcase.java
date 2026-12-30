import java.util.ArrayList;
import java.util.List;

/** Asks every reason what to bring. It never needs to know what the reasons are. */
class Suitcase {
    private final List<Reason> reasons;

    Suitcase(List<Reason> reasons) { this.reasons = List.copyOf(reasons); }

    String packFor(Trip trip) {
        List<String> things = new ArrayList<>();
        for (Reason r : reasons) things.addAll(r.pack(trip));
        return String.join(", ", things);
    }
}
