/** No internet needed. If the knee aches, rain is coming. */
record GrandpasKnee(boolean aches) implements Forecast {
    public int rainChance(String day) { return aches ? 90 : 10; }
}
