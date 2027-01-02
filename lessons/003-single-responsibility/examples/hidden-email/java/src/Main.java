import java.util.HashMap;
import java.util.Map;

public class Main {
    public static void main(String[] args) {
        var ana = new Customer("Ana", "ana@example.com");
        // Stands in for a cache such as Redis. A real one is another server, and entries can expire.
        Map<String, String> cache = new HashMap<>();
        var cached = new CachedCustomer();

        System.out.println("One class writes both");
        var shared = new CustomerText();
        cache.put("customer:7", shared.write(ana));
        System.out.println("Support screen: " + shared.write(ana));
        System.out.println("Order email goes to: " + cached.read(cache.get("customer:7")).email());

        System.out.println("One class each");
        cache.put("customer:7", cached.write(ana));
        System.out.println("Support screen: " + new SupportScreen().show(ana));
        System.out.println("Order email goes to: " + cached.read(cache.get("customer:7")).email());
    }
}
