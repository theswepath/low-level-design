/** A real channel would call an email provider here. This one returns the text it would send. */
// region: email
class EmailChannel implements Channel {
    public String send(String user, String message) {
        return "[EMAIL] " + user + ": " + message
            + " | shop.com/track";
    }
}
// endregion
