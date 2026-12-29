/** Pretend cloud: always has room. A real one would upload the photo. */
class CloudFolder implements PhotoStore {
    public String name() { return "Cloud folder"; }

    public boolean save(String photo) { return true; }
}
