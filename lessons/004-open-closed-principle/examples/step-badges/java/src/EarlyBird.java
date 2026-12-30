class EarlyBird implements Badge {
    public String name() { return "Early Bird"; }
    public boolean earnedBy(Walk walk) { return walk.startHour() < 7; }
}
