import java.util.HashMap;
import java.util.Map;
import java.util.Optional;

/** Stands in for cloud storage that every server can reach. A real one adds a network, logins and errors. */
class CloudBucket implements FileStore {
    private final Map<String, String> objects = new HashMap<>();

    public void save(String name, String data) { objects.put(name, data); }
    public Optional<String> load(String name) { return Optional.ofNullable(objects.get(name)); }
}
