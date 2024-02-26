import csv
from src.models.dish import Dish
from src.models.ingredient import Ingredient


class MenuData:
    def __init__(self, source_path: str) -> None:
        self.source_path = source_path
        self.dishes = self.load_data()

    def load_data(self):
        all_dishes = set()

        with open(self.source_path, "r", encoding="utf-8") as file:
            reader = csv.reader(file)
            header, *data = reader

            for dish_name, price, ingredient, amount in data:
                curr_dish = next(
                    (dish for dish in all_dishes if dish.name == dish_name),
                    None)

                if curr_dish is None:
                    curr_dish = Dish(dish_name, float(price))
                    all_dishes.add(curr_dish)

                curr_dish.add_ingredient_dependency(Ingredient(ingredient),
                                                    int(amount))

        return all_dishes
