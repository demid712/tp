import unittest
from unittest.mock import MagicMock


class PriceApi:
    def get(self, item):
        pass


class Cart:
    def __init__(self, api):
        self.api = api
        self.items = []

    def add(self, item):
        if not item:
            raise ValueError("empty")
        self.items.append(item)

    def total(self):
        s = 0
        for x in self.items:
            p = self.api.get(x)
            if p is None:
                raise ValueError("no price")
            s += p
        return s


class TestCart(unittest.TestCase):
    def setUp(self):
        self.m = MagicMock(PriceApi)
        self.c = Cart(self.m)

    def test_add(self):
        self.c.add("milk")
        self.assertEqual(self.c.items, ["milk"])
        with self.assertRaises(ValueError):
            self.c.add("")

    def test_total(self):
        self.assertEqual(self.c.total(), 0)
        self.m.get.return_value = 100
        self.c.add("milk")
        self.c.add("bread")
        self.assertEqual(self.c.total(), 200)
        self.assertEqual(self.m.get.call_count, 2)

    def test_no_price(self):
        self.m.get.return_value = None
        self.c.add("milk")
        with self.assertRaises(ValueError):
            self.c.total()
        self.m.get.assert_called_once_with("milk")


unittest.main()