from typing import Dict, List

from services.inventory_control import InventoryMapping
from services.menu_data import MenuData

DATA_PATH = "data/menu_base_data.csv"
INVENTORY_PATH = "data/inventory_base_data.csv"


class MenuBuilder:
    def __init__(self, data_path=DATA_PATH, inventory_path=INVENTORY_PATH):
        self.menu_data = MenuData(data_path)
        self.inventory = InventoryMapping(inventory_path)

    def make_order(self, dish_name: str) -> None:
        try:
            dish_to_order = next(dish for dish in self.menu_data.dishes
                                 if dish.name == dish_name)
        except StopIteration:
            raise ValueError("Dish does not exist")

        self.inventory.consume_recipe(dish_to_order.recipe)

    def get_main_menu(self, restriction=None) -> List[Dict]:
        menu_items = []

        for dish in self.menu_data.dishes:
            if restriction and restriction in dish.get_restrictions():
                continue
            if not all(ingredient in self.inventory.inventory
                       for ingredient in dish.get_ingredients()):
                continue

            menu_item_dict = {
                "dish_name": dish.name,
                "ingredients": dish.get_ingredients(),
                "price": dish.price,
                "restrictions": dish.get_restrictions(),
            }
            menu_items.append(menu_item_dict)

        return menu_items
