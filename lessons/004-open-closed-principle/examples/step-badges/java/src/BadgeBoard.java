import java.util.List;
import java.util.stream.Collectors;

/** Collects what a walk earned. A new badge can't hide an old one. */
class BadgeBoard {
    private final List<Badge> badges;

    BadgeBoard(List<Badge> badges) { this.badges = List.copyOf(badges); }

    String earnedBy(Walk walk) {
        String names = badges.stream().filter(b -> b.earnedBy(walk)).map(Badge::name)
            .collect(Collectors.joining(" + "));
        return names.isEmpty() ? "no badges yet" : names;
    }
}
