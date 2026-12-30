record StationLocker(String name) implements Locker {
    public boolean store(Parcel parcel) { return parcel.kilos() <= PROMISED_KILOS; }
}
