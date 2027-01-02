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
        var file = new InvoiceFile();
        var big = new Invoice(List.of(new Item("Grand piano", 123456789), new Item("Stool", 100000), new Item("Felt", 99905)));

        check("total_adds_up_the_items", 123656694, big.total());

        check("paper_puts_a_comma_in_big_prices",
            "Grand piano  $1,234,567.89\nStool  $1,000.00\nFelt  $999.05\nTotal  $1,236,566.94", new InvoicePrinter().print(big));

        check("file_never_has_a_comma_in_a_price",
            "Grand piano: 1234567.89\nStool: 1000.00\nFelt: 999.05\n", file.write(big));

        check("big_invoice_loads_back_the_same", big.items(), file.read(file.write(big)).items());

        check("file_saved_before_the_split_still_loads", List.of(new Item("Tuning", 9500)), file.read("Tuning: 95.00\n").items());

        var colon = new Invoice(List.of(new Item("Visit: evening", 4005)));
        check("name_with_a_colon_survives_saving", colon.items(), file.read(file.write(colon)).items());

        if (failures > 0) System.exit(1);
    }
}
