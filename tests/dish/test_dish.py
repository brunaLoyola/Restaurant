from src.models.dish import Dish
from src.models.ingredient import Ingredient
import pytest


# Req 2
def test_dish():
    camarao_pizza = Dish("Pizza de Camarão", 50.00)
    assert camarao_pizza.name == "Pizza de Camarão"
    assert camarao_pizza.price == 50.00
    assert repr(camarao_pizza) == "Dish('Pizza de Camarão', R$50.00)"

    mussarela_pizza = Dish("Pizza de Mussarela", 40.00)
    assert mussarela_pizza.name == "Pizza de Mussarela"
    assert mussarela_pizza.price == 40.00
    assert repr(mussarela_pizza) == "Dish('Pizza de Mussarela', R$40.00)"

    camarao_pizza_copy = Dish("Pizza de Camarão", 50.00)
    assert hash(camarao_pizza) != hash(mussarela_pizza)
    assert hash(camarao_pizza) == hash(camarao_pizza_copy)
    assert camarao_pizza != mussarela_pizza
    assert camarao_pizza == camarao_pizza_copy

    camarao_ingredient = Ingredient("camarão")
    camarao_pizza.add_ingredient_dependency(camarao_ingredient, 2)
    assert camarao_pizza.get_ingredients() == {camarao_ingredient}
    assert camarao_pizza.get_restrictions() == camarao_ingredient.restrictions

    mussarela = Ingredient("queijo mussarela")
    mussarela_pizza.add_ingredient_dependency(mussarela, 1)
    assert mussarela_pizza.get_ingredients() == {mussarela}
    assert mussarela_pizza.get_restrictions() == mussarela.restrictions

    with pytest.raises(TypeError):
        Dish("Pizza de Mussarela", "40.00")
    with pytest.raises(ValueError):
        Dish("Pizza de Mussarela", -40.00)
