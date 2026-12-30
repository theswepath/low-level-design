/** One offer. It looks at a cart and says how many cents it takes off. Zero means "not for this cart". */
// region: discount
interface Discount {
    int centsOff(Cart cart);
}
// endregion
