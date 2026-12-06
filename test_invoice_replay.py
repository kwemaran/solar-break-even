import unittest
from decimal import Decimal
from invoice_replay import replay


class InvoiceTest(unittest.TestCase):
    def test_published_totals_including_rate_change(self):
        rows = list(replay())
        self.assertEqual(len(rows), 3)
        self.assertEqual([r[1] for r in rows], list(map(Decimal, ["1774.83", "1839.48", "1577.72"])))
