import java.util.List;

/** Dependency-free tests, so all you need is a JDK. */
public class SitterTest {
    static int failures = 0;

    static void check(String name, Object want, Object got) {
        boolean ok = want.equals(got);
        if (!ok) failures++;
        System.out.println((ok ? "PASS " : "FAIL ") + name + (ok ? "" : " want=" + want + " got=" + got));
    }

    public static void main(String[] args) {
        List<Sitter> all = List.of(new Neighbor("Joy"), new Brother("Andre"), new Feeder("Feeder"));

        boolean full = true;
        for (Sitter s : all) {
            var cat = new Cat();
            s.visit(cat);
            full &= cat.bowl == 100;
        }
        check("every_sitter_leaves_a_full_bowl", true, full);

        var spoiled = new Cat();
        new Brother("Andre").visit(spoiled);
        check("doing_more_is_fine", List.of(100, 1), List.of(spoiled.bowl, spoiled.treats));

        var cat = new Cat();
        boolean fed = true;
        for (int day = 0; day < 7; day++) {
            all.get(day % all.size()).visit(cat);
            fed &= cat.bowl == 100;
            cat.eat();
        }
        check("week_away_never_leaves_the_cat_hungry", true, fed);

        if (failures > 0) System.exit(1);
    }
}
