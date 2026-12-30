import java.util.List;

public class Main {
    public static void main(String[] args) {
        var board = new BadgeBoard(List.of(new TenThousand(), new EarlyBird()));
        show("Mon", new Walk(4000, 9), board);
        show("Tue", new Walk(12000, 6), board);
    }

    private static void show(String day, Walk walk, BadgeBoard board) {
        System.out.println(day + ": " + walk.steps() + " steps at " + walk.startHour() + ":00, " + board.earnedBy(walk));
    }
}
