import unittest
from pilot_gate import decide, example


class PilotGateTest(unittest.TestCase):
    def test_abstain_at_uncertainty_and_error_limits(self):
        bills = [100] * 12
        self.assertEqual(decide(bills, bills, 50, 50)[1], "withhold ranking")
        self.assertEqual(decide(bills, [95]*12, 1000, 0)[1], "fail bill replay")

    def test_worked_example(self):
        a, b, gap = example()
        self.assertEqual(decide(a, b, gap, 100)[1], "withhold ranking")
