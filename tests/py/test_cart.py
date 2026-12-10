from pyapp.shop.cart import Cart


def test_count():
    c = Cart()
    c.add("apple", 2)
    c.add("pear")
    assert c.count() == 3
