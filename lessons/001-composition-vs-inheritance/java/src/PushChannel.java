// A real channel would call a provider here. This one returns the delivered text.
// region: class
class PushChannel implements Channel {
    public String send(String user, String message) {
        return "[PUSH] " + user + ": " + message;
    }
}
// endregion
