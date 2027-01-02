import java.util.Optional;

/** What the photo service needs, in its own words. Nothing about folders or buckets. */
// region: store
interface FileStore {
    void save(String name, String data);
    Optional<String> load(String name);
}
// endregion
