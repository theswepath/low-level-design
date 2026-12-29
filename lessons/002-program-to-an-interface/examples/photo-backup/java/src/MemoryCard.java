class MemoryCard implements PhotoStore {
    private int roomLeft;

    MemoryCard(int room) { roomLeft = room; }

    public String name() { return "Memory card"; }

    public boolean save(String photo) {
        if (roomLeft == 0) return false;
        roomLeft--;
        return true;
    }
}
