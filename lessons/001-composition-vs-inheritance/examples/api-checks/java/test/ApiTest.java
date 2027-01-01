import java.util.List;

/** Dependency-free tests, so all you need is a JDK. */
public class ApiTest {
    static int failures = 0;

    static void check(String name, Object want, Object got) {
        boolean ok = want.equals(got);
        if (!ok) failures++;
        System.out.println((ok ? "PASS " : "FAIL ") + name + (ok ? "" : " want=" + want + " got=" + got));
    }

    public static void main(String[] args) {
        var stranger = new Request("", 500);

        check("stops_at_the_first_check_that_says_no", List.of(401, 429), List.of(
            new Api(List.of(new LoginCheck(), new LimitCheck())).handle(stranger),
            new Api(List.of(new LimitCheck(), new LoginCheck())).handle(stranger)));
        check("no_checks_lets_everyone_in", 200, new Api(List.of()).handle(stranger));
        check("public_page_skips_the_login_check", 200, new Api(List.of(new LimitCheck())).handle(new Request("", 1)));

        Check closed = request -> 503;
        check("api_accepts_a_check_it_has_never_seen", 503, new Api(List.of(closed)).handle(new Request("Ana", 1)));

        if (failures > 0) System.exit(1);
    }
}
