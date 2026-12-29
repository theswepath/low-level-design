public class Main {
    public static void main(String[] args) {
        var trip = new TripToWork(6);
        System.out.println(trip.plan(new Bike()));
        System.out.println(trip.plan(new Bus(6)));
    }
}
