import pytest
from practicum.burger import Burger
from unittest.mock import Mock
from practicum.ingredient_types import INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING


@pytest.fixture
def burger():
    return Burger()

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
