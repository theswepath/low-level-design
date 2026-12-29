import java.util.List;

public class HomeTest {
    static int failures = 0;

    static void check(String name, Object want, Object got) {
        boolean ok = want.equals(got);
        if (!ok) failures++;
        System.out.println((ok ? "PASS " : "FAIL ") + name + (ok ? "" : " want=" + want + " got=" + got));
    }

    public static void main(String[] args) {
        var home = new Home();
        check("empty_room_does_nothing", List.of(), home.goodNight());
        home.add(new Lamp("Lamp"));
        home.add(new Thermostat(18));
        check("good_night_reaches_every_device", List.of("Lamp is off", "Thermostat set to 18 C"), home.goodNight());
        home.add(() -> "Fan is off");
        check("new_device_joins_the_routine",
            List.of("Lamp is off", "Thermostat set to 18 C", "Fan is off"), home.goodNight());
        if (failures > 0) System.exit(1);
    }
}
