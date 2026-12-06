import unittest
from granada_study import rate, study


class GranadaReplay(unittest.TestCase):
    def test_tariff_boundaries(self):
        hours = [0, 1, 6, 7, 12, 13, 22, 23]
        self.assertEqual([rate(h) for h in hours], [.086337, .059067, .059067,
                         .086337, .086337, .109321, .109321, .086337])

    def test_study(self):
        rows = list(study())
        self.assertEqual(len(rows), 27)
        for row in rows:
            self.assertTrue(0 < row[3] <= 1)
            self.assertTrue(.086337 <= row[4] <= .109321)
