// The version that does all three jobs. One change for the paper breaks the saved file.
import java.util.ArrayList;
import java.util.List;

public class Before {
    public static void main(String[] args) {
        var invoice = new Invoice(List.of(new Item("New chain", 4500), new Item("Brake pads", 1850)));
        System.out.println(invoice.print());
        try {
            Invoice.load(invoice.save());
            throw new IllegalStateException("this version was supposed to break");
        } catch (NumberFormatException e) {
            System.out.println("Can't load the file: " + e.getMessage());
        }
    }
}

record Item(String name, int cents) { }

class Invoice {
    private final List<Item> items;

    Invoice(List<Item> items) {
        this.items = List.copyOf(items);
    }

    // region: jobs
    int total() {
        return items.stream().mapToInt(Item::cents).sum();
    }

    String print() {
        return rows() + "Total: " + dollars(total());
    }
    String save() { return rows(); }

    private String rows() {
        String text = "";
        for (Item i : items)
            text += i.name() + ": " + dollars(i.cents()) + "\n";
        return text;
    }
    // endregion

    // Before Maya asked for a dollar sign, rows() used i.cents() here, and load() worked.
    static Invoice load(String text) {
        List<Item> items = new ArrayList<>();
        for (String row : text.lines().toList()) {
            int split = row.lastIndexOf(": ");
            items.add(new Item(row.substring(0, split), Integer.parseInt(row.substring(split + 2))));
        }
        return new Invoice(items);
    }

    private static String dollars(int cents) {
        return String.format("$%d.%02d", cents / 100, cents % 100);
    }
}
