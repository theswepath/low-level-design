class TenThousand implements Badge {
    public String name() { return "Ten Thousand"; }
    public boolean earnedBy(Walk walk) { return walk.steps() >= 10_000; }
}
