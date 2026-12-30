/** Ten percent off when the plants add up to $50 or more. */
// region: big
class BigOrder implements Discount {
    public int centsOff(Cart cart) {
        if (cart.total() < 5000) return 0;
        return cart.total() / 10;
    }
}
// endregion
