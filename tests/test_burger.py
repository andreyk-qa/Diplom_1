import pytest
from unittest.mock import Mock
from practicum.ingredient_types import INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING


@pytest.fixture
def mock_bun():
    bun = Mock()
    bun.get_name.return_value = "black bun"
    bun.get_price.return_value = 100.0
    return bun


@pytest.fixture
def mock_ingredient_factory():
    def _factory(ingredient_type, name, price):
        ingredient = Mock()
        ingredient.get_name.return_value = name
        ingredient.get_price.return_value = price
        ingredient.get_type.return_value = ingredient_type
        return ingredient
    return _factory


@pytest.fixture
def mock_ingredient_sauce(mock_ingredient_factory):
    return mock_ingredient_factory(INGREDIENT_TYPE_SAUCE, "hot sauce", 50.0)


@pytest.fixture
def mock_ingredient_filling(mock_ingredient_factory):
    return mock_ingredient_factory(INGREDIENT_TYPE_FILLING, "cutlet", 75.0)


class TestBurger:

    def test_burger_init(self, burger):
        assert burger.bun is None
        assert burger.ingredients == []

    def test_set_buns(self, burger, mock_bun):
        burger.set_buns(mock_bun)
        assert burger.bun == mock_bun

    def test_add_ingredient(self, burger, mock_ingredient_sauce):
        burger.add_ingredient(mock_ingredient_sauce)
        assert len(burger.ingredients) == 1
        assert burger.ingredients[0] == mock_ingredient_sauce

    def test_remove_ingredient(self, burger, mock_ingredient_sauce, mock_ingredient_filling):
        burger.add_ingredient(mock_ingredient_sauce)
        burger.add_ingredient(mock_ingredient_filling)

        burger.remove_ingredient(0)

        assert len(burger.ingredients) == 1
        assert burger.ingredients[0] == mock_ingredient_filling

    def test_move_ingredient(self, burger, mock_ingredient_factory):
        ingr1 = mock_ingredient_factory(INGREDIENT_TYPE_SAUCE, "sauce1", 10.0)
        ingr2 = mock_ingredient_factory(INGREDIENT_TYPE_FILLING, "filling1", 20.0)
        ingr3 = mock_ingredient_factory(INGREDIENT_TYPE_SAUCE, "sauce2", 15.0)

        burger.add_ingredient(ingr1)
        burger.add_ingredient(ingr2)
        burger.add_ingredient(ingr3)

        burger.move_ingredient(2, 0)

        assert burger.ingredients[0] == ingr3
        assert burger.ingredients[1] == ingr1
        assert burger.ingredients[2] == ingr2

    def test_get_price(self, burger, mock_bun, mock_ingredient_sauce, mock_ingredient_filling):
        burger.set_buns(mock_bun)

        burger.add_ingredient(mock_ingredient_sauce)
        burger.add_ingredient(mock_ingredient_filling)

        expected_price = (2 * mock_bun.get_price.return_value + mock_ingredient_sauce.get_price.return_value + mock_ingredient_filling.get_price.return_value)

        assert burger.get_price() == expected_price

    def test_get_receipt_only_bun(self, burger, mock_bun):
        burger.set_buns(mock_bun)

        expected_receipt = (
            f"(==== {mock_bun.get_name.return_value} ====)\n"
            f"(==== {mock_bun.get_name.return_value} ====)\n\n"
            f"Price: {2 * mock_bun.get_price.return_value}"
        )

        assert burger.get_receipt() == expected_receipt

    @pytest.mark.parametrize("ingredient_type, ingredient_name, expected_type_in_receipt, ingredient_price", [
        (INGREDIENT_TYPE_SAUCE, "hot sauce", "sauce", 15.0),
        (INGREDIENT_TYPE_FILLING, "cutlet", "filling", 30.0),
        (INGREDIENT_TYPE_SAUCE, "chili sauce", "sauce", 25.0),
        (INGREDIENT_TYPE_FILLING, "cheese", "filling", 40.0)
    ])
    def test_get_receipt_with_different_ingredients(self, burger, mock_bun, mock_ingredient_factory,
                                                           ingredient_type, ingredient_name,
                                                           expected_type_in_receipt, ingredient_price):
        burger.set_buns(mock_bun)

        mock_ingredient = mock_ingredient_factory(ingredient_type, ingredient_name, ingredient_price)
        burger.add_ingredient(mock_ingredient)

        total_price = 2 * mock_bun.get_price.return_value + ingredient_price

        expected_receipt = (
            f"(==== {mock_bun.get_name.return_value} ====)\n"
            f"= {expected_type_in_receipt} {ingredient_name} =\n"
            f"(==== {mock_bun.get_name.return_value} ====)\n\n"
            f"Price: {total_price}"
        )

        assert burger.get_receipt() == expected_receipt
