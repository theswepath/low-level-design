// A real channel would call a provider here. This one returns the delivered text.
// region: class
class SmsChannel implements Channel {
    public String send(String user, String message) {
        return "[SMS] " + user + ": " + message;
    }
}
// endregion
