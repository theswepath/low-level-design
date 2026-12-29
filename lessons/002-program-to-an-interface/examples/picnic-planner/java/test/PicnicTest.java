public class PicnicTest {
    static int failures = 0;

    static void check(String name, Object want, Object got) {
        boolean ok = want.equals(got);
        if (!ok) failures++;
        System.out.println((ok ? "PASS " : "FAIL ") + name + (ok ? "" : " want=" + want + " got=" + got));
    }

    public static void main(String[] args) {
        check("dry_day_means_picnic", "Saturday: 20% chance of rain, pack the sandwiches",
            new PicnicPlanner(new PhoneApp()).plan("Saturday"));
        check("wet_day_means_stay_in", "Sunday: 70% chance of rain, eat on the sofa",
            new PicnicPlanner(new PhoneApp()).plan("Sunday"));
        Forecast desert = day -> 0;
        check("planner_trusts_any_forecast", "Friday: 0% chance of rain, pack the sandwiches",
            new PicnicPlanner(desert).plan("Friday"));
        if (failures > 0) System.exit(1);
    }
}
