public class TripTest {
    static int failures = 0;

    static void check(String name, Object want, Object got) {
        boolean ok = want.equals(got);
        if (!ok) failures++;
        System.out.println((ok ? "PASS " : "FAIL ") + name + (ok ? "" : " want=" + want + " got=" + got));
    }

    public static void main(String[] args) {
        check("bike_time_depends_on_distance", "Leave 12 minutes before work", new TripToWork(3).plan(new Bike()));
        check("bus_adds_the_wait", "Leave 16 minutes before work", new TripToWork(3).plan(new Bus(10)));
        Ride teleporter = km -> 0;
        check("trip_works_with_any_ride", "Leave 0 minutes before work", new TripToWork(3).plan(teleporter));
        if (failures > 0) System.exit(1);
    }
}
