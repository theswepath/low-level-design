import java.util.List;
import java.util.stream.Collectors;

/** A drink HAS extras. There is no LatteWithOatMilkAndExtraShot class. */
record Drink(String name, int baseCents, List<Extra> extras) {
    int priceCents() {
        return baseCents + extras.stream().mapToInt(Extra::cents).sum();
    }

    String label() {
        String added = extras.stream().map(x -> " + " + x.name()).collect(Collectors.joining());
        return String.format("%s%s: $%d.%02d", name, added, priceCents() / 100, priceCents() % 100);
    }
}
