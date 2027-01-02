/** What the support team sees. Change it when the screen should show something else. */
// region: screen
class SupportScreen {
    String show(Customer c) {
        return c.name() + ", " + hide(c.email());
    }

    static String hide(String email) {
        return email.charAt(0) + "***" + email.substring(email.indexOf('@'));
    }
}
// endregion
