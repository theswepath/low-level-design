import java.util.List;

/** Dependency-free tests, so all you need is a JDK. */
public class InvoiceTest {
    static int failures = 0;

    static void check(String name, Object want, Object got) {
        boolean ok = want.equals(got);
        if (!ok) failures++;
        System.out.println((ok ? "PASS " : "FAIL ") + name + (ok ? "" : " want=" + want + " got=" + got));
    }

    public static void main(String[] args) {
        var invoice = new Invoice(List.of(new Item("Bell", 905), new Item("Tire", 3000)));
        var file = new InvoiceFile();

        check("total_adds_up_the_items", 3905, invoice.total());

        check("paper_shows_dollars_and_a_total", "Bell: $9.05\nTire: $30.00\nTotal: $39.05",
            new InvoicePrinter().print(invoice));

        check("file_keeps_plain_cents", "Bell: 905\nTire: 3000\n", file.write(invoice));

        check("saved_invoice_comes_back_the_same", invoice.items(), file.read(file.write(invoice)).items());

        var odd = new Invoice(List.of(new Item("Wheel: front", 6000)));
        check("name_with_a_colon_survives_saving", odd.items(), file.read(file.write(odd)).items());

        if (failures > 0) System.exit(1);
    }
}
