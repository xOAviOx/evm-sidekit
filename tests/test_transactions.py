import unittest

from tools import transactions


class TestTransactions(unittest.TestCase):
    def test_creations(self):
        result = transactions.creations(
            [
                {"from": "0xab", "to": None, "value": "0x2"},
                {"from": "0xab", "to": "0xcd", "value": "0x4"},
            ]
        )
        self.assertEqual(result, [0])
