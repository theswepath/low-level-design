import java.util.List;

public class SignUpTest {
    static int failures = 0;

    static void check(String name, Object want, Object got) {
        boolean ok = want.equals(got);
        if (!ok) failures++;
        System.out.println((ok ? "PASS " : "FAIL ") + name + (ok ? "" : " want=" + want + " got=" + got));
    }

    public static void main(String[] args) {
        var form = new SignUpForm(List.of(new LongEnough(), new HasNumber(), new NoSpaces()));
        check("good_password_has_nothing_to_fix", "looks good", form.check("bluebird9"));
        check("short_password_is_told_so", "make it 8 or longer", form.check("bird9"));
        check("every_broken_rule_is_listed", "make it 8 or longer; add a number; leave out the spaces",
            form.check("a b"));
        if (failures > 0) System.exit(1);
    }
}
