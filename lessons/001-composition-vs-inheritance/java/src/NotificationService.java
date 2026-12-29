import java.util.ArrayList;
import java.util.List;

// region: service
class NotificationService {
    private final List<Channel> channels;

    NotificationService(List<Channel> channels) {
        this.channels = new ArrayList<>(channels);
    }

    List<String> notifyUser(String user, String message) {
        List<String> sent = new ArrayList<>();
        for (Channel channel : channels) {
            sent.add(channel.send(user, message));
        }
        return sent;
    }
    // endregion

    void addChannel(Channel channel) {
        channels.add(channel);
    }
}
