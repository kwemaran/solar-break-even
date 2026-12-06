import unittest
from pilot_review import review


class BillReviewTests(unittest.TestCase):
    def test_real_summary(self):
        row = dict(period="year", baseline_utility="162883", post_utility="5615", ppa_payment="76400")
        self.assertEqual(review([row])["bill_change"], 80868)
        self.assertEqual(review([row])["lease_fee_at_parity"], 76400)
        with self.assertRaises(ValueError):
            review([row, row])

    def test_credits(self):
        row = dict(period="one", baseline_utility="20", post_utility="-5", ppa_payment="10")
        self.assertEqual(review([row])["bill_change"], 15)
