import unittest

from tools import ranges


class TestRanges(unittest.TestCase):
    def test_batches(self):
        result = ranges.batches({"start": 2, "end": 6, "size": 3})
        self.assertEqual(result, [[2, 4], [5, 6]])

    def test_filters(self):
        result = ranges.filters({"start": 2, "end": 6, "size": 3})
        self.assertEqual(
            result,
            [
                {"fromBlock": "0x2", "toBlock": "0x4"},
                {"fromBlock": "0x5", "toBlock": "0x6"},
            ],
        )

    def test_sizes(self):
        result = ranges.sizes({"start": 2, "end": 6, "size": 3})
        self.assertEqual(result, [3, 2])
