import java.util.List;

public class Main {
    public static void main(String[] args) {
        // region: main
        var school = new Invoice(List.of(
            new Item("Piano repair", 125000),
            new Item("Tuning", 9500)));

        String page = new InvoicePrinter().print(school);

        var file = new InvoiceFile();
        String saved = file.write(school);
        Invoice loaded = file.read(saved);
        // endregion

        page.lines().forEach(row -> System.out.println("Paper | " + row));
        saved.lines().forEach(row -> System.out.println("File  | " + row));
        System.out.println("Loaded back: $" + InvoicePrinter.pretty(loaded.total()));
    }
}
