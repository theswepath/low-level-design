/** Five dollars off somebody's first order. */
// region: first
class FirstOrder implements Discount {
    public int centsOff(Cart cart) {
        return cart.firstOrder() ? 500 : 0;
    }
}
// endregion
