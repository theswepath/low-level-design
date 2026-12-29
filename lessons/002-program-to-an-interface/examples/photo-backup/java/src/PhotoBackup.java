import java.util.List;

/** Knows how to back up photos. Doesn't know where they end up. */
class PhotoBackup {
    private final PhotoStore store;

    PhotoBackup(PhotoStore store) { this.store = store; }

    String run(List<String> photos) {
        int saved = 0;
        for (String photo : photos) {
            if (store.save(photo)) saved++;
        }
        return store.name() + ": " + saved + " saved, " + (photos.size() - saved) + " did not fit";
    }
}
