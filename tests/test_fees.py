import unittest

from tools import fees


class TestFees(unittest.TestCase):
    def test_effective(self):
        result = fees.effective({"base": 10, "tip": 3, "cap": 20, "gas": 100})
        self.assertEqual(result, 13)

    def test_priority(self):
        result = fees.priority({"base": 10, "tip": 3, "cap": 20, "gas": 100})
        self.assertEqual(result, 3)

    def test_total(self):
        result = fees.total({"base": 10, "tip": 3, "cap": 20, "gas": 100})
        self.assertEqual(result, 1300)
