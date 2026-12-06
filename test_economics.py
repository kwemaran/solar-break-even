import unittest
from economics import screen


class EconomicsTests(unittest.TestCase):
    def test_two_years(self):
        # Year one saves 15, year two saves 7.5, upkeep costs 2 each year.
        value, ceiling, year = screen(100, .5, .2, .1, 20, 2, 2, 2, 0, .5)
        self.assertAlmostEqual(value, .5)
        self.assertAlmostEqual(ceiling, 20.5)
        self.assertEqual(year, 2)

    def test_discount(self):
        value, ceiling, year = screen(110, 1, 1, 0, 110, 0, 0, 1, .1, 0)
        self.assertAlmostEqual(value, -10)
        self.assertAlmostEqual(ceiling, 100)
        self.assertIsNone(year)

    def test_invalid(self):
        with self.assertRaises(ValueError):
            screen(1, 1.2, 1, 0, 1, 0, 0, 1, 0, 0)
