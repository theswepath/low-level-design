/** For the shop, which sells eggs in sixes and flour by the kilo. Change it when the packs change. */
class ShoppingList {
    String text(Recipe r) {
        return "Buy: " + count(packs(r.eggs(), 6), "box", "boxes") + " of 6 eggs, "
            + count(packs(r.flourGrams(), 1000), "bag", "bags") + " of flour";
    }

    private static int packs(int need, int size) { return (need + size - 1) / size; }

    private static String count(int n, String one, String many) { return n + " " + (n == 1 ? one : many); }
}
