import unittest

from tools import ballot


class TestBallot(unittest.TestCase):
    def test_cast(self):
        result = ballot.cast({"yes": 3, "no": 3, "abstain": 2, "quorum": 7})
        self.assertEqual(result, 8)

    def test_quorate(self):
        result = ballot.quorate({"yes": 3, "no": 3, "abstain": 2, "quorum": 7})
        self.assertEqual(result, True)

    def test_passes(self):
        result = ballot.passes({"yes": 3, "no": 3, "abstain": 2, "quorum": 7})
        self.assertEqual(result, False)
