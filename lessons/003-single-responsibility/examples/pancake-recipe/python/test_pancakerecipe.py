import unittest

from pancakerecipe import KitchenCard, Recipe, ShoppingList


class RecipeTest(unittest.TestCase):
    def test_recipe_grows_with_the_guests(self):
        self.assertEqual([(r.eggs, r.flour_grams) for r in (Recipe(2), Recipe(4))], [(2, 250), (4, 500)])

    def test_kitchen_card_says_what_to_do(self):
        self.assertEqual(KitchenCard().text(Recipe(4)), "Whisk 4 eggs into 500 g of flour")

    def test_shopping_list_rounds_up_to_whole_packs(self):
        self.assertEqual(ShoppingList().text(Recipe(9)), "Buy: 2 boxes of 6 eggs, 2 bags of flour")
