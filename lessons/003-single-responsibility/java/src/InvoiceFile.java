import java.util.ArrayList;
import java.util.List;
import java.util.Locale;

/** The text in a saved file: how to write it, and how to read it back. Change it when the file format changes. */
// region: file
class InvoiceFile {
    String write(Invoice invoice) {
        String text = "";
        for (Item i : invoice.items()) {
            text += i.name() + ": ";
            text += plain(i.cents()) + "\n";
        }
        return text;
    }

    private String plain(int cents) {
        double dollars = cents / 100.0;
        return String.format(Locale.US, "%.2f", dollars);
    }
    // endregion

    Invoice read(String text) {
        List<Item> items = new ArrayList<>();
        for (String row : text.lines().toList()) {
            int split = row.lastIndexOf(": ");  // the last one, because a name can have a colon too
            double dollars = Double.parseDouble(row.substring(split + 2));
            items.add(new Item(row.substring(0, split), (int) Math.round(dollars * 100)));
        }
        return new Invoice(items);
    }
}
