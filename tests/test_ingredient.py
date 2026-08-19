from praktikum.ingredient import Ingredient

class TestIngredient:
    def test_ingredient_get_price(self):
        ingredient = Ingredient(name = 'test_ingredient', price = 100, ingredient_type = 'test_type')
        assert ingredient.get_price() == 100

    def test_ingredient_get_name(self):
        ingredient = Ingredient(name='test_ingredient', price=100, ingredient_type='test_type')
        assert ingredient.get_name() == 'test_ingredient'

    def test_ingredient_get_type(self):
        ingredient = Ingredient(name='test_ingredient', price=100, ingredient_type='test_type')
        assert ingredient.get_type() == 'test_type'
