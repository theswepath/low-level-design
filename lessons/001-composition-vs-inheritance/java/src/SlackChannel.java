// A real channel would call a provider here. This one returns the delivered text.
// region: class
class SlackChannel implements Channel {
    public String send(String user, String message) {
        return "[SLACK] " + user + ": " + message;
    }
}
// endregion
