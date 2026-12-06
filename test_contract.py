import json
import unittest
from pathlib import Path
from contract_study import evaluate


class ContractTest(unittest.TestCase):
    def test_known_cash_flows(self):
        c = json.loads(Path("examples/shared-contract.json").read_text())
        c.update(years=1, monthly_generation=[10]*12, monthly_self_use=[1]*12,
                 grant=0, real_return=0, annual_upkeep=0, replacement_cost=0,
                 capital_cost=600, school_min_share=.5, import_rate=10)
        case = evaluate(c)
        self.assertTrue(case["passes"])
        self.assertEqual(case["partner_npv"], 0)
        self.assertEqual(case["school_year_one"], 600)
        c["monthly_extra_charge"] = 110
        case = evaluate(c)
        self.assertFalse(case["passes"])
        self.assertIsNone(case["required_partner_pct"])
        self.assertEqual(case["school_year_one"], -120)
