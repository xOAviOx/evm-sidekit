import unittest

from tools import signers


class TestSigners(unittest.TestCase):
    def test_matched(self):
        result = signers.matched(
            {"owners": ["a", "b"], "approved": ["A", "a", "x"], "threshold": 2}
        )
        self.assertEqual(result, 1)

    def test_unknown(self):
        result = signers.unknown(
            {"owners": ["a", "b"], "approved": ["A", "a", "x"], "threshold": 2}
        )
        self.assertEqual(result, ["x"])

    def test_needed(self):
        result = signers.needed(
            {"owners": ["a", "b"], "approved": ["A", "a", "x"], "threshold": 2}
        )
        self.assertEqual(result, 1)
