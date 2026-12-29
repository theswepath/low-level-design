import java.util.ArrayList;
import java.util.List;

/** Knows what the text in a saved file looks like: how to write it, and how to read it back. */
// region: file
class InvoiceFile {
    String write(Invoice invoice) {
        String text = "";
        for (Item i : invoice.items()) {
            text += i.name() + ": ";
            text += i.cents() + "\n";
        }
        return text;
    }
    // endregion

    Invoice read(String text) {
        List<Item> items = new ArrayList<>();
        for (String row : text.lines().toList()) {
            int split = row.lastIndexOf(": ");  // the last one, because a name can have a colon too
            items.add(new Item(row.substring(0, split), Integer.parseInt(row.substring(split + 2))));
        }
        return new Invoice(items);
    }
}
