import unittest

from shop import shipping


class Test(unittest.TestCase):
    def test_it(self):
        self.assertEqual(shipping.cost(6000), 0)
