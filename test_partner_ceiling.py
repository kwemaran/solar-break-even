import unittest
from partner_ceiling import screen


class CeilingTest(unittest.TestCase):
    def test_grant_threshold_is_zero_npv(self):
        required, npv, grant = screen(49112, .08, 6500, 0)
        self.assertGreater(required, 1)
        self.assertLess(npv, 0)
        required, npv, _ = screen(49112, .08, 6500, grant)
        self.assertAlmostEqual(npv, 0)
        self.assertAlmostEqual(required, .70)
