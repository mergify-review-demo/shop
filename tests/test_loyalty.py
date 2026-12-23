import unittest

from shop import loyalty


class Test(unittest.TestCase):
    def test_it(self):
        self.assertEqual(loyalty.points(1999), 19)
