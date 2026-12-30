import java.util.List;

public class SuitcaseTest {
    static int failures = 0;

    static void check(String name, Object want, Object got) {
        boolean ok = want.equals(got);
        if (!ok) failures++;
        System.out.println((ok ? "PASS " : "FAIL ") + name + (ok ? "" : " want=" + want + " got=" + got));
    }

    public static void main(String[] args) {
        var suitcase = new Suitcase(List.of(new Always(), new Rain(), new Beach()));
        check("sunny_day_at_home_needs_only_the_basics", "keys, phone", suitcase.packFor(new Trip("Home", false)));
        check("rain_brings_an_umbrella", "keys, phone, umbrella", suitcase.packFor(new Trip("City", true)));
        check("beach_in_the_rain_packs_for_both", "keys, phone, umbrella, towel, sunscreen",
            suitcase.packFor(new Trip("Beach", true)));
        if (failures > 0) System.exit(1);
    }
}
