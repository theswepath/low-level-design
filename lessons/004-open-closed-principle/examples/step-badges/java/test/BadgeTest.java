import java.util.List;

public class BadgeTest {
    static int failures = 0;

    static void check(String name, Object want, Object got) {
        boolean ok = want.equals(got);
        if (!ok) failures++;
        System.out.println((ok ? "PASS " : "FAIL ") + name + (ok ? "" : " want=" + want + " got=" + got));
    }

    public static void main(String[] args) {
        var board = new BadgeBoard(List.of(new TenThousand(), new EarlyBird()));
        check("short_walk_earns_nothing", "no badges yet", board.earnedBy(new Walk(9_999, 7)));
        check("long_walk_earns_the_steps_badge", "Ten Thousand", board.earnedBy(new Walk(10_000, 12)));
        check("one_walk_can_earn_two_badges", "Ten Thousand + Early Bird", board.earnedBy(new Walk(15_000, 5)));
        if (failures > 0) System.exit(1);
    }
}
