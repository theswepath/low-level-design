/** The bus is faster, but first you wait for it. */
record Bus(int waitMinutes) implements Ride {
    public int minutesFor(int km) { return waitMinutes + km * 2; }
}
