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

    def test_closure_risk_allocation(self):
        from settlement_stress import cases
        rows = {r[1]: r for r in cases() if r[0] == "closure_credit_banked"}
        self.assertGreater(rows["realized savings share"][2], 0)
        self.assertLess(rows["fixed lease"][2], 0)
        self.assertLess(rows["all-output PPA"][2], 0)
