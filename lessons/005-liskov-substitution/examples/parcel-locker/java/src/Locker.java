/** The promise: any parcel up to 10 kilos fits. A stand-in may take more, never less. */
interface Locker {
    int PROMISED_KILOS = 10;

    String name();
    boolean store(Parcel parcel);
}
