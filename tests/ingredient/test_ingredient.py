from src.models.ingredient import Ingredient, Restriction

# Req 1


def test_ingredient():
    camarao_ingredient = Ingredient("Camarão")
    farinha_ingredient = Ingredient("Farinha")
    assert camarao_ingredient.name == "Camarão"
    assert camarao_ingredient.restrictions == set()
    assert camarao_ingredient.__hash__() == hash(camarao_ingredient.name)
    assert camarao_ingredient != farinha_ingredient
    assert camarao_ingredient == Ingredient("Camarão")
    assert camarao_ingredient.__repr__() == "Ingredient('Camarão')"

    # Adicionando restrições para o camarão
    camarao_ingredient.restrictions.add(Restriction.SEAFOOD)

    assert camarao_ingredient.restrictions == {Restriction.SEAFOOD}

    # Adicionando restrições para a farinha
    farinha_ingredient.restrictions.add(Restriction.GLUTEN)

    assert farinha_ingredient.restrictions == {Restriction.GLUTEN}
