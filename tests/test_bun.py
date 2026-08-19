from praktikum.bun import Bun

class TestBun:
    def test_bun_get_name(self):
        bun = Bun(name='test_bun', price=100)
        assert bun.get_name() == 'test_bun'

    def test_bun_get_price(self):
        bun = Bun(name='test_bun', price=100)
        assert bun.get_price() == 100
