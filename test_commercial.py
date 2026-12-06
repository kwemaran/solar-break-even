import unittest
from commercial_models import compare


class AgreementTests(unittest.TestCase):
    def test_one_year_contracts(self):
        rows = compare(100, .6, 2, 1, 80, 10, 5, 1, 0, 0,
                       100, 1.5, 10, .75, 2, 1.6, 5, 20)
        self.assertEqual(rows["Equipment lease"], (0, 60, 25, 0))
        self.assertEqual(rows["On-site PPA"], (0, 30, 55, 0))
        for actual, expected in zip(rows["Community solar"], (10, 0, 35, 30)):
            self.assertAlmostEqual(actual, expected)

    def test_no_generation(self):
        rows = compare(0, 0, 2, 1, 80, 0, 5, 1, 0, 0, 20, 1, 10, 0, 2, 1)
        self.assertEqual(rows["Equipment lease"][1], -20)
        self.assertEqual(rows["Community solar"], (10, 0, -95, 0))
