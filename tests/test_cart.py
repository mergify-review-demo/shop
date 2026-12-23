import unittest

from shop import cart


class TestTotal(unittest.TestCase):
    def test_total(self):
        self.assertEqual(cart.total([100, 250]), 350)
