import unittest

from economics import viable_share_range


class ThresholdTests(unittest.TestCase):
    def test_linear_tariffs(self):
        self.assertEqual(viable_share_range(-30, 70), (.3, 1))
        self.assertEqual(viable_share_range(30, -70), (0, .3))

    def test_all_none_and_endpoints(self):
        self.assertEqual(viable_share_range(0, 0), (0, 1))
        self.assertIsNone(viable_share_range(-2, -2))
        self.assertEqual(viable_share_range(-2, 0), (1, 1))
        self.assertEqual(viable_share_range(0, -2), (0, 0))
