import java.util.Optional;

/** Dependency-free tests, so all you need is a JDK. */
public class PhotoTest {
    static int failures = 0;

    static void check(String name, Object want, Object got) {
        boolean ok = want.equals(got);
        if (!ok) failures++;
        System.out.println((ok ? "PASS " : "FAIL ") + name + (ok ? "" : " want=" + want + " got=" + got));
    }

    public static void main(String[] args) {
        new PhotoService(new ServerDisk()).upload("ana", "hi");
        check("photo_on_one_disk_is_missing_on_the_other_server", "not found", new PhotoService(new ServerDisk()).show("ana"));

        var bucket = new CloudBucket();
        new PhotoService(bucket).upload("ana", "hi");
        check("shared_bucket_works_from_every_server", "hi", new PhotoService(bucket).show("ana"));

        new PhotoService(bucket).upload("ana", "new");
        check("saving_again_replaces_the_old_photo", "new", new PhotoService(bucket).show("ana"));

        FileStore empty = new FileStore() {
            public void save(String name, String data) { }
            public Optional<String> load(String name) { return Optional.empty(); }
        };
        check("service_accepts_a_store_it_has_never_seen", "not found", new PhotoService(empty).show("ana"));

        if (failures > 0) System.exit(1);
    }
}
