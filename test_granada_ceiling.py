import unittest
from granada_ceiling import split_case


class PriceBoundaryTest(unittest.TestCase):
    def test_price_crossing_and_host_retention(self):
        ceiling = split_case(.8, .10, 20000)[0]
        for delta in (-1, 0, 1):
            _, partner, host, owner = split_case(.8, .10, ceiling + delta)
            self.assertAlmostEqual(partner, -delta)
            self.assertGreater(host, 0)
            self.assertAlmostEqual(owner, host + partner)
