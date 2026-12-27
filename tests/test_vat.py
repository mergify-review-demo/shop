import unittest

from shop import vat


class Test(unittest.TestCase):
    def test_it(self):
        self.assertEqual(vat.amount(1000), 200)
