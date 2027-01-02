/** Dependency-free tests, so all you need is a JDK. */
public class CustomerTest {
    static int failures = 0;

    static void check(String name, Object want, Object got) {
        boolean ok = want.equals(got);
        if (!ok) failures++;
        System.out.println((ok ? "PASS " : "FAIL ") + name + (ok ? "" : " want=" + want + " got=" + got));
    }

    public static void main(String[] args) {
        var omar = new Customer("Diaz, Omar", "omar@example.com");
        var cached = new CachedCustomer();
        check("one_text_for_both_loses_the_email", "o***@example.com", cached.read(new CustomerText().write(omar)).email());
        check("support_screen_hides_the_email", "Diaz, Omar, o***@example.com", new SupportScreen().show(omar));
        check("cache_keeps_the_real_email", omar, cached.read(cached.write(omar)));
        if (failures > 0) System.exit(1);
    }
}
