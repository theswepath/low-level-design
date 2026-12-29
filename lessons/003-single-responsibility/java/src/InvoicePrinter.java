// region: printer
class InvoicePrinter {
    String print(Invoice invoice) {
        String page = "";
        for (Item i : invoice.items()) {
            page += i.name() + ": ";
            page += dollars(i.cents()) + "\n";
        }
        return page + "Total: " + dollars(invoice.total());
    }
    // endregion

    /** 1850 cents becomes "$18.50". */
    static String dollars(int cents) {
        return String.format("$%d.%02d", cents / 100, cents % 100);
    }
}
