from pyapp.shop.pricing import price_with_tax


def test_price_with_tax():
    assert price_with_tax(100) == 108.0
