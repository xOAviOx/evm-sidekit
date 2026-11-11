import unittest

from tools import allocation


class TestAllocation(unittest.TestCase):
    def test_floor(self):
        result = allocation.floor({"total": 10, "weights": [1, 2, 1]})
        self.assertEqual(result, [2, 5, 2])

    def test_dust(self):
        result = allocation.dust({"total": 10, "weights": [1, 2, 1]})
        self.assertEqual(result, 1)

    def test_exact(self):
        result = allocation.exact({"total": 10, "weights": [1, 2, 1]})
        self.assertEqual(result, [3, 5, 2])
