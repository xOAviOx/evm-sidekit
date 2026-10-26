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

    def test_senders(self):
        result = transactions.senders(
            [
                {"from": "0xab", "to": None, "value": "0x2"},
                {"from": "0xab", "to": "0xcd", "value": "0x4"},
            ]
        )
        self.assertEqual(result, {"0xab": 2})

    def test_value(self):
        result = transactions.value(
            [
                {"from": "0xab", "to": None, "value": "0x2"},
                {"from": "0xab", "to": "0xcd", "value": "0x4"},
            ]
        )
        self.assertEqual(result, 6)
