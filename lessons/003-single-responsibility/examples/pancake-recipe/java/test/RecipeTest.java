public class RecipeTest {
    static int failures = 0;

    static void check(String name, Object want, Object got) {
        boolean ok = want.equals(got);
        if (!ok) failures++;
        System.out.println((ok ? "PASS " : "FAIL ") + name + (ok ? "" : " want=" + want + " got=" + got));
    }

    static String amounts(int people) {
        var r = new Recipe(people);
        return r.eggs() + " eggs, " + r.flourGrams() + " g";
    }

    public static void main(String[] args) {
        check("recipe_grows_with_the_guests", "2 eggs, 250 g / 4 eggs, 500 g", amounts(2) + " / " + amounts(4));
        check("kitchen_card_says_what_to_do", "Whisk 4 eggs into 500 g of flour",
            new KitchenCard().text(new Recipe(4)));
        check("shopping_list_rounds_up_to_whole_packs", "Buy: 2 boxes of 6 eggs, 2 bags of flour",
            new ShoppingList().text(new Recipe(9)));
        if (failures > 0) System.exit(1);
    }
}
