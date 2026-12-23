import unittest

from shop import stock


class Test(unittest.TestCase):
    def test_it(self):
        self.assertEqual(stock.available(0, 1), False)
