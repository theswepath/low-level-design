import java.util.List;

/** Dependency-free tests, so all you need is a JDK. */
public class LockerTest {
    static int failures = 0;

    static void check(String name, Object want, Object got) {
        boolean ok = want.equals(got);
        if (!ok) failures++;
        System.out.println((ok ? "PASS " : "FAIL ") + name + (ok ? "" : " want=" + want + " got=" + got));
    }

    public static void main(String[] args) {
        var station = new StationLocker("station");
        var garage = new GarageLocker("garage");
        var heaviest = new Parcel("Promised", Locker.PROMISED_KILOS);

        check("every_locker_takes_ten_kilos", List.of(true, true), List.of(station.store(heaviest), garage.store(heaviest)));
        check("taking_more_is_fine", List.of(false, true),
            List.of(station.store(new Parcel("Bike", 20)), garage.store(new Parcel("Bike", 20))));

        var courier = new Courier();
        courier.deliver(List.of(heaviest, heaviest, heaviest), List.of(station, garage));
        check("courier_never_carries_a_parcel_home", List.of(3, 0), List.of(courier.log.size(), courier.carriedHome));

        if (failures > 0) System.exit(1);
    }
}
