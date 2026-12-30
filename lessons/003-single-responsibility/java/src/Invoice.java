import java.util.List;

// region: invoice
class Invoice {
    private final List<Item> items;

    Invoice(List<Item> items) {
        this.items = List.copyOf(items);
    }

    List<Item> items() { return items; }

    int total() {
        return items.stream().mapToInt(Item::cents).sum();
    }
}
// endregion
