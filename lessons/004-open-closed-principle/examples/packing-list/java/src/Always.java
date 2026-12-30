import java.util.List;

class Always implements Reason {
    public List<String> pack(Trip trip) { return List.of("keys", "phone"); }
}
