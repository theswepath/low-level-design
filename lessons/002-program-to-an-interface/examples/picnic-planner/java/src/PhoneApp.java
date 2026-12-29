import java.util.Map;

/** Pretend weather app with its numbers built in. A real one would ask a weather service. */
class PhoneApp implements Forecast {
    private final Map<String, Integer> chances = Map.of("Saturday", 20, "Sunday", 70);

    public int rainChance(String day) { return chances.getOrDefault(day, 50); }
}
