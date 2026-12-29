import java.util.List;

public class PhotoBackupTest {
    static int failures = 0;

    static void check(String name, Object want, Object got) {
        boolean ok = want.equals(got);
        if (!ok) failures++;
        System.out.println((ok ? "PASS " : "FAIL ") + name + (ok ? "" : " want=" + want + " got=" + got));
    }

    public static void main(String[] args) {
        var photos = List.of("a.jpg", "b.jpg");
        check("counts_saved_photos", "Cloud folder: 2 saved, 0 did not fit",
            new PhotoBackup(new CloudFolder()).run(photos));
        check("reports_photos_that_did_not_fit", "Memory card: 1 saved, 1 did not fit",
            new PhotoBackup(new MemoryCard(1)).run(photos));
        check("backup_works_with_any_store", "Broken disk: 0 saved, 2 did not fit",
            new PhotoBackup(new BrokenDisk()).run(photos));
        if (failures > 0) System.exit(1);
    }

    static class BrokenDisk implements PhotoStore {
        public String name() { return "Broken disk"; }

        public boolean save(String photo) { return false; }
    }
}
