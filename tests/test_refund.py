import unittest

from shop import refund


class Test(unittest.TestCase):
    def test_it(self):
        self.assertEqual(refund.refund(1000, 400), 400)
