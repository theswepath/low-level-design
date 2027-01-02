// One class prints invoices, saves them and loads them. Maya asked for a comma in the big prices on paper.
// The price that goes into the saved file comes from the same little method, so the file got the comma too.
import java.util.ArrayList;
import java.util.List;
import java.util.Locale;

public class Before {
    public static void main(String[] args) {
        String leo = new Invoice(List.of(new Item("Tuning", 9500))).save();
        String school = new Invoice(List.of(new Item("Piano repair", 125000), new Item("Tuning", 9500))).save();

        System.out.println("Leo's invoice: loaded, $" + Invoice.money(Invoice.load(leo).total()));
        try {
            Invoice.load(school);
            throw new IllegalStateException("this version was supposed to break");
        } catch (NumberFormatException e) {
            System.out.println("The school's invoice: can't load it");
            System.out.println("NumberFormatException: " + e.getMessage());
        }
    }
}

record Item(String name, int cents) { }

class Invoice {
    private final List<Item> items;

    Invoice(List<Item> items) {
        this.items = List.copyOf(items);
    }

    int total() {
        return items.stream().mapToInt(Item::cents).sum();
    }

    // region: jobs
    String print() {
        String page = "";
        for (Item i : items)
            page += i.name() + "  $" + money(i.cents()) + "\n";
        return page + "Total  $" + money(total());
    }

    String save() {
        String text = "";
        for (Item i : items)
            text += i.name() + ": " + money(i.cents()) + "\n";
        return text;
    }
    // endregion

    // region: money
    static String money(int cents) {
        double dollars = cents / 100.0;
        // It was "%.2f" until today.
        return String.format(Locale.US, "%,.2f", dollars);
    }
    // endregion

    static Invoice load(String text) {
        List<Item> items = new ArrayList<>();
        for (String row : text.lines().toList()) {
            int split = row.lastIndexOf(": ");
            double dollars = Double.parseDouble(row.substring(split + 2));
            items.add(new Item(row.substring(0, split), (int) Math.round(dollars * 100)));
        }
        return new Invoice(items);
    }
}
