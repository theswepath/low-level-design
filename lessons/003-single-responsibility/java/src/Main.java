import java.util.List;

public class Main {
    public static void main(String[] args) {
        // region: main
        var invoice = new Invoice(List.of(
            new Item("New chain", 4500),
            new Item("Brake pads", 1850)));

        print(new InvoicePrinter().print(invoice));

        var file = new InvoiceFile();
        String saved = file.write(invoice);
        Invoice loaded = file.read(saved);
        // endregion

        saved.lines().forEach(row -> print("In the file: " + row));
        print("Read back: " + InvoicePrinter.dollars(loaded.total()));
    }

    private static void print(String text) {
        System.out.println(text);
    }
}
