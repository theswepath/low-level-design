/** For the cook. Change it when the instructions are confusing. */
class KitchenCard {
    String text(Recipe r) {
        return "Whisk " + r.eggs() + " eggs into " + r.flourGrams() + " g of flour";
    }
}
