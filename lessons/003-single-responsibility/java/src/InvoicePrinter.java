import java.util.Locale;

/** The page a customer reads. Change it when the paper should look different. */
// region: printer
class InvoicePrinter {
    String print(Invoice invoice) {
        String page = "";
        for (Item i : invoice.items()) {
            page += i.name() + "  $";
            page += pretty(i.cents()) + "\n";
        }
        return page + "Total  $" + pretty(invoice.total());
    }

    static String pretty(int cents) {
        double dollars = cents / 100.0;
        return String.format(Locale.US, "%,.2f", dollars);
    }
}
// endregion
