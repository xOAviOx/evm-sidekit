import unittest

from tools import token_units


class TestTokenUnits(unittest.TestCase):
    def test_parts(self):
        result = token_units.parts({"amount": 105, "decimals": 2})
        self.assertEqual(result, [1, 5])

    def test_fixed(self):
        result = token_units.fixed({"amount": 105, "decimals": 2})
        self.assertEqual(result, "1.05")

    def test_compact(self):
        result = token_units.compact({"amount": 105, "decimals": 2})
        self.assertEqual(result, "1.05")
