import unittest

from tools import receipts


class TestReceipts(unittest.TestCase):
    def test_success(self):
        result = receipts.success(
            {
                "status": "0x1",
                "gasUsed": "0x20",
                "effectiveGasPrice": "0xa",
                "logs": [{"address": "A"}],
            }
        )
        self.assertEqual(result, True)

    def test_execution(self):
        result = receipts.execution(
            {
                "status": "0x1",
                "gasUsed": "0x20",
                "effectiveGasPrice": "0xa",
                "logs": [{"address": "A"}],
            }
        )
        self.assertEqual(result, 320)

    def test_emitters(self):
        result = receipts.emitters(
            {
                "status": "0x1",
                "gasUsed": "0x20",
                "effectiveGasPrice": "0xa",
                "logs": [{"address": "A"}],
            }
        )
        self.assertEqual(result, ["a"])
