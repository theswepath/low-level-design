public class Main {
    public static void main(String[] args) {
        var home = new Home();
        home.add(new Lamp("Bedroom lamp"));
        home.add(new Thermostat(18));
        home.goodNight().forEach(System.out::println);

        System.out.println("--- after buying a door lock ---");
        home.add(new DoorLock("Front door"));
        home.goodNight().forEach(System.out::println);
    }
}
