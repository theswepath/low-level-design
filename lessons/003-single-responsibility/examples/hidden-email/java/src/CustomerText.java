/** The version with the bug: the support screen and the cache both use this text. */
// region: shared
class CustomerText {
    String write(Customer c) {
        return c.name() + ", " + SupportScreen.hide(c.email());
    }
}
// endregion
