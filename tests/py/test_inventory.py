from pyapp.shop.inventory import in_stock


def test_in_stock():
    assert in_stock("apple") and not in_stock("pear")
