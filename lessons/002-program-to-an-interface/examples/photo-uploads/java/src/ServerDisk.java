import java.util.HashMap;
import java.util.Map;
import java.util.Optional;

/** Stands in for the disk inside one server. Every server has its own. */
class ServerDisk implements FileStore {
    private final Map<String, String> folder = new HashMap<>();

    public void save(String name, String data) { folder.put("/photos/" + name, data); }
    public Optional<String> load(String name) { return Optional.ofNullable(folder.get("/photos/" + name)); }
}
