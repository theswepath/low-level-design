public class Main {
    public static void main(String[] args) {
        var recipe = new Recipe(6);
        System.out.println(new KitchenCard().text(recipe));
        System.out.println(new ShoppingList().text(recipe));
    }
}
