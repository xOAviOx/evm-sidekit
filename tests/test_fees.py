import unittest

from tools import fees


class TestFees(unittest.TestCase):
    def test_effective(self):
        result = fees.effective({"base": 10, "tip": 3, "cap": 20, "gas": 100})
        self.assertEqual(result, 13)
