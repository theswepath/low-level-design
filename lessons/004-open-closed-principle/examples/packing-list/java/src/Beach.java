import java.util.List;

class Beach implements Reason {
    public List<String> pack(Trip trip) {
        return trip.place().equals("Beach") ? List.of("towel", "sunscreen") : List.of();
    }
}
