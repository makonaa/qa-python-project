from praktikum.burger import Burger
from unittest.mock import Mock, patch
import pytest
from data.param_data_for_burger import *

class TestBurger:
    def test_burger_set_buns(self):
        bun = Mock()
        burger = Burger()
        burger.set_buns(bun)
        assert burger.bun == bun

    def test_burger_add_ingredient(self):
        ingredient = Mock()
        burger = Burger()
        burger.add_ingredient(ingredient)
        assert burger.ingredients == [ingredient]

    def test_burger_remove_ingredient(self):
        ingredient_1 = Mock()
        ingredient_2 = Mock()
        burger = Burger()
        burger.ingredients = [ingredient_1, ingredient_2]
        burger.remove_ingredient(0)
        assert burger.ingredients == [ingredient_2]

    def test_burger_move_ingredient(self):
        ingredient_1 = Mock()
        ingredient_2 = Mock()
        ingredient_3 = Mock()
        burger = Burger()
        burger.ingredients = [ingredient_1, ingredient_2, ingredient_3]
        burger.move_ingredient(index=0, new_index=2)
        assert burger.ingredients == [ingredient_2, ingredient_3, ingredient_1]

    @pytest.mark.parametrize('bun, ingredient', [burger_1, burger_2, burger_3])
    def test_burger_get_price(self, bun, ingredient):
        final_sum = 0
        test_bun = Mock()
        test_bun.get_price.return_value = bun
        final_sum += bun*2
        burger = Burger()
        burger.bun = test_bun
        for item in ingredient:
            test_ingredient = Mock()
            test_ingredient.get_price.return_value = item
            burger.ingredients += [test_ingredient]
            final_sum += item
        assert burger.get_price() == final_sum

    @patch('praktikum.burger.Burger.get_price', return_value=100)
    def test_burger_get_receipt(self, mock_get_price):
        bun = Mock()
        bun.get_name.return_value = 'test_bun'
        ingredient = Mock()
        ingredient.get_type.return_value = 'test_type'
        ingredient.get_name.return_value = 'test_ingredient'
        burger = Burger()
        burger.bun = bun
        burger.ingredients = [ingredient]
        receipt = burger.get_receipt()

        mock_get_price.assert_called_once()
        assert all(item in receipt for item in ['(==== test_bun ====)', '= test_type test_ingredient =', 'Price: 100'])
