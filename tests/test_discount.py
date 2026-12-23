import unittest

from shop import discount


class Test(unittest.TestCase):
    def test_it(self):
        self.assertEqual(discount.apply(1000, 20), 800)
