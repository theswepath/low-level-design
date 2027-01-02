/** Runs on every server. It knows the promise, and not where the photos end up. */
// region: service
class PhotoService {
    private final FileStore store;

    PhotoService(FileStore store) {
        this.store = store;
    }

    void upload(String user, String photo) {
        store.save(user + ".jpg", photo);
    }

    String show(String user) {
        return store.load(user + ".jpg").orElse("not found");
    }
}
// endregion
