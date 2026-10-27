import unittest

from tools import blocks


class TestBlocks(unittest.TestCase):
    def test_depth(self):
        result = blocks.depth({"height": 90, "head": 99, "target": 12})
        self.assertEqual(result, 9)

    def test_confirmations(self):
        result = blocks.confirmations({"height": 90, "head": 99, "target": 12})
        self.assertEqual(result, 10)

    def test_remaining(self):
        result = blocks.remaining({"height": 90, "head": 99, "target": 12})
        self.assertEqual(result, 2)
