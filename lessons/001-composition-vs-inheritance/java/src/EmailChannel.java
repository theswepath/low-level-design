// A real channel would call a provider here. This one returns the delivered text.
// region: class
class EmailChannel implements Channel {
    public String send(String user, String message) {
        return "[EMAIL] " + user + ": " + message;
    }
}
// endregion
