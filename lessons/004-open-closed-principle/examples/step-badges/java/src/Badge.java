/** One badge. It decides for itself whether a walk earns it. */
interface Badge {
    String name();
    boolean earnedBy(Walk walk);
}
