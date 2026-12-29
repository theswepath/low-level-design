import java.util.ArrayList;
import java.util.List;

/** A home HAS devices. It is not a kind of lamp, and it never asks what each device is. */
class Home {
    private final List<Device> devices = new ArrayList<>();

    void add(Device device) {
        devices.add(device);
    }

    List<String> goodNight() {
        return devices.stream().map(Device::goodNight).toList();
    }
}
