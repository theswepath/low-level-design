/** The text kept in the cache: how to write it, and how to read it back. */
// region: cached
class CachedCustomer {
    String write(Customer c) {
        return c.name() + ", " + c.email();
    }

    Customer read(String text) {
        int split = text.lastIndexOf(", ");
        String name = text.substring(0, split);
        return new Customer(name, text.substring(split + 2));
    }
}
// endregion
