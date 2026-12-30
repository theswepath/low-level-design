import java.util.List;

/** What somebody wants to buy. Money is kept in whole cents, so nothing gets rounded by surprise. */
record Cart(List<Integer> prices, boolean firstOrder) {
    int total() { return prices.stream().mapToInt(Integer::intValue).sum(); }
}
