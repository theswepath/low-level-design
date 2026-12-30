/** Takes up to 25 kilos. It asks for less from the courier, so it can stand in anywhere. */
record GarageLocker(String name) implements Locker {
    public boolean store(Parcel parcel) { return parcel.kilos() <= 25; }
}
