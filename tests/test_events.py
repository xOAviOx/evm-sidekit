import unittest

from tools import events


class TestEvents(unittest.TestCase):
    def test_counts(self):
        result = events.counts(
            [{"topics": ["0xaa", "0x01"]}, {"topics": []}, {"topics": ["0xaa"]}]
        )
        self.assertEqual(result, {"0xaa": 2})

    def test_unindexed(self):
        result = events.unindexed(
            [{"topics": ["0xaa", "0x01"]}, {"topics": []}, {"topics": ["0xaa"]}]
        )
        self.assertEqual(result, [1])

    def test_depths(self):
        result = events.depths(
            [{"topics": ["0xaa", "0x01"]}, {"topics": []}, {"topics": ["0xaa"]}]
        )
        self.assertEqual(result, [2, 0, 1])
