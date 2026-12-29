public class QuizTest {
    static int failures = 0;

    static void check(String name, Object want, Object got) {
        boolean ok = want.equals(got);
        if (!ok) failures++;
        System.out.println((ok ? "PASS " : "FAIL ") + name + (ok ? "" : " want=" + want + " got=" + got));
    }

    public static void main(String[] args) {
        var cats = new Score("Cats", java.util.List.of(5, 0, 9));
        check("score_adds_up_the_rounds", 14, cats.total());
        check("host_reads_out_a_friendly_line", "The Cats have 14 points. Well played!", new QuizHost().announce(cats));
        check("score_sheet_keeps_every_round", "Cats;5;0;9", new ScoreSheet().row(cats));
        if (failures > 0) System.exit(1);
    }
}
