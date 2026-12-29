from pancakerecipe import KitchenCard, Recipe, ShoppingList

recipe = Recipe(6)
print(KitchenCard().text(recipe))
print(ShoppingList().text(recipe))
