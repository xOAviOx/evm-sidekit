import unittest

from tools import ranges


class TestRanges(unittest.TestCase):
    def test_batches(self):
        result = ranges.batches({"start": 2, "end": 6, "size": 3})
        self.assertEqual(result, [[2, 4], [5, 6]])
