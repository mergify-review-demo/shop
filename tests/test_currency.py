import unittest

from shop import currency


class Test(unittest.TestCase):
    def test_it(self):
        self.assertEqual(currency.euros(1999), '19.99 EUR')
