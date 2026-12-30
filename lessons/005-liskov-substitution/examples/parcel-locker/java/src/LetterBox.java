/** Only takes 1 kilo. It looks like a small locker, but it can't keep the promise, so it isn't one. */
record LetterBox(String name) {
    boolean post(Parcel parcel) { return parcel.kilos() <= 1; }
}
