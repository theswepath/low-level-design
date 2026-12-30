import java.util.List;

class Rain implements Reason {
    public List<String> pack(Trip trip) { return trip.rain() ? List.of("umbrella") : List.of(); }
}
