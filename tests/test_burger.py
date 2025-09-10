import pytest
from unittest.mock import Mock
from praktikum.burger import Burger
from praktikum.bun import Bun
from praktikum.ingredient import Ingredient
from data.burger_test_data import BurgerTestData


class TestBurger:

    def test_burger_initialization(self):
        burger = Burger()
        assert burger.bun is None
        assert burger.ingredients == []

    def test_set_bun(self):
        burger = Burger()
        bun = Mock(spec=Bun)
        burger.set_buns(bun)
        assert burger.bun is bun

    def test_add_ingredient(self):
        burger = Burger()
        ing = Mock(spec=Ingredient)
        burger.add_ingredient(ing)
        assert ing in burger.ingredients

    def test_remove_ingredient(self):
        burger = Burger()
        ing = Mock(spec=Ingredient)
        burger.add_ingredient(ing)
        burger.remove_ingredient(0)
        assert ing not in burger.ingredients

    def test_move_ingredient(self):
        burger = Burger()
        ing1, ing2 = Mock(spec=Ingredient), Mock(spec=Ingredient)
        burger.add_ingredient(ing1)
        burger.add_ingredient(ing2)
        burger.move_ingredient(0, 1)
        assert burger.ingredients == [ing2, ing1]

    @pytest.mark.parametrize("bun_price, ingredients_prices, expected", BurgerTestData.PRICE_COMBINATIONS)
    def test_get_price(self, bun_price, ingredients_prices, expected):
        burger = Burger()
        bun = Mock(spec=Bun)
        bun.get_price.return_value = bun_price
        burger.set_buns(bun)
        for price in ingredients_prices:
            ing = Mock(spec=Ingredient)
            ing.get_price.return_value = price
            burger.add_ingredient(ing)
        assert burger.get_price() == expected

    @pytest.mark.parametrize("bun_name, bun_price, ingredients_data, expected_receipt",
                             BurgerTestData.RECEIPT_COMBINATIONS)
    def test_get_receipt(self, bun_name, bun_price, ingredients_data, expected_receipt):
        burger = Burger()
        bun = Mock(spec=Bun)
        bun.get_name.return_value = bun_name
        bun.get_price.return_value = bun_price
        burger.set_buns(bun)

        for ing_type, ing_name, ing_price in ingredients_data:
            ing = Mock(spec=Ingredient)
            ing.get_type.return_value = ing_type
            ing.get_name.return_value = ing_name
            ing.get_price.return_value = ing_price
            burger.add_ingredient(ing)

        assert burger.get_receipt() == expected_receipt
