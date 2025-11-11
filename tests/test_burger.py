import pytest
from practicum.ingredient_types import INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING


class TestBurger:

    def test_set_buns_affects_price(self, burger, mock_bun):
        burger.set_buns(mock_bun)
        price = burger.get_price()
        assert price == 200.0

    def test_add_ingredient_affects_price(self, burger, mock_bun, mock_ingredient_sauce):
        burger.set_buns(mock_bun)
        initial_price = burger.get_price()
        burger.add_ingredient(mock_ingredient_sauce)
        new_price = burger.get_price()

        assert new_price == initial_price + 50.0

    def test_remove_ingredient_affects_price(self, burger, mock_bun, mock_ingredient_sauce, mock_ingredient_filling):
        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_ingredient_sauce)
        burger.add_ingredient(mock_ingredient_filling)

        price_before = burger.get_price()
        burger.remove_ingredient(0)
        price_after = burger.get_price()

        assert price_after == price_before - 50.0

    def test_move_ingredient_affects_receipt_order(self, burger, mock_bun, mock_ingredient_factory):
        burger.set_buns(mock_bun)
        ingr1 = mock_ingredient_factory(INGREDIENT_TYPE_SAUCE, "sauce1", 10.0)
        ingr2 = mock_ingredient_factory(INGREDIENT_TYPE_FILLING, "filling1", 20.0)
        ingr3 = mock_ingredient_factory(INGREDIENT_TYPE_SAUCE, "sauce2", 15.0)

        burger.add_ingredient(ingr1)
        burger.add_ingredient(ingr2)
        burger.add_ingredient(ingr3)

        receipt_before = burger.get_receipt()
        burger.move_ingredient(2, 0)
        receipt_after = burger.get_receipt()


        assert receipt_before != receipt_after
        assert "= sauce sauce2 =" in receipt_after.split('\n')[1]

    def test_get_price_calculates_total_correctly(self, burger, mock_bun, mock_ingredient_sauce,
                                                  mock_ingredient_filling):
        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_ingredient_sauce)
        burger.add_ingredient(mock_ingredient_filling)

        total_price = burger.get_price()

        assert total_price == 325.0

    def test_get_receipt_includes_bun_name(self, burger, mock_bun):
        burger.set_buns(mock_bun)
        receipt = burger.get_receipt()

        assert "black bun" in receipt
        assert "(==== black bun ====)" in receipt

    def test_get_receipt_includes_ingredients(self, burger, mock_bun, mock_ingredient_sauce):
        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_ingredient_sauce)

        receipt = burger.get_receipt()

        assert "hot sauce" in receipt
        assert "= sauce hot sauce =" in receipt

    def test_get_receipt_includes_total_price(self, burger, mock_bun, mock_ingredient_sauce):
        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_ingredient_sauce)

        receipt = burger.get_receipt()
        total_price = burger.get_price()

        assert f"Price: {total_price}" in receipt
        assert "Price: 250.0" in receipt

    @pytest.mark.parametrize("ingredient_type, ingredient_name, expected_type_in_receipt", [
        (INGREDIENT_TYPE_SAUCE, "hot sauce", "sauce"),
        (INGREDIENT_TYPE_FILLING, "cutlet", "filling"),
        (INGREDIENT_TYPE_SAUCE, "chili sauce", "sauce"),
        (INGREDIENT_TYPE_FILLING, "cheese", "filling")
    ])
    def test_get_receipt_formats_ingredient_types_correctly(self, burger, mock_bun, mock_ingredient_factory,
                                                            ingredient_type, ingredient_name, expected_type_in_receipt):
        burger.set_buns(mock_bun)
        mock_ingredient = mock_ingredient_factory(ingredient_type, ingredient_name, 15.0)
        burger.add_ingredient(mock_ingredient)

        receipt = burger.get_receipt()

        expected_line = f"= {expected_type_in_receipt} {ingredient_name} ="
        assert expected_line in receipt
