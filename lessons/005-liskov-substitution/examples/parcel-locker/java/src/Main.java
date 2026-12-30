import java.util.List;

public class Main {
    public static void main(String[] args) {
        var courier = new Courier();
        courier.deliver(
            List.of(new Parcel("Books", 9), new Parcel("Lamp", 3), new Parcel("Boots", 2)),
            List.of(new StationLocker("station locker"), new GarageLocker("garage locker")));
        courier.log.forEach(System.out::println);
        System.out.println("Carried home: " + courier.carriedHome);
    }
}
