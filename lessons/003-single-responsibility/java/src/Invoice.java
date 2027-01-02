import java.util.List;

/** The items and the sums. Change it when Maya charges in a new way. */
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
