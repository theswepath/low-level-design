interface PhotoStore {
    String name();

    /** Returns false when there is no room left. */
    boolean save(String photo);
}
