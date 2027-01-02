import java.util.ArrayList;
import java.util.List;

/** Has channels. It never needs to know which ones. */
// region: notifier
class Notifier {
    private final List<Channel> channels;

    Notifier(List<Channel> channels) {
        this.channels = new ArrayList<>(channels);
    }

    List<String> send(String user, String message) {
        List<String> sent = new ArrayList<>();
        for (Channel channel : channels)
            sent.add(channel.send(user, message));
        return sent;
    }
    // endregion

    void add(Channel channel) {
        channels.add(channel);
    }
}
