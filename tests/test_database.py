from praktikum.database import Database

class TestDatabase:
    def test_database_available_buns(self):
        db = Database()
        db_bun_list = db.available_buns()
        assert isinstance(db_bun_list, list) and len(db_bun_list) == 3

    def test_database_available_ingredients(self):
        db = Database()
        db_ingredient_list = db.available_ingredients()
        assert isinstance(db_ingredient_list, list) and len(db_ingredient_list) == 6
