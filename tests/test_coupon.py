import unittest

from shop import coupon


class Test(unittest.TestCase):
    def test_it(self):
        self.assertEqual(coupon.normalize(' save10 '), 'SAVE10')
