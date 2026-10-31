import unittest

from tools import cadence


class TestCadence(unittest.TestCase):
    def test_intervals(self):
        result = cadence.intervals([20, 30, 50])
        self.assertEqual(result, [10, 20])

    def test_typical(self):
        result = cadence.typical([20, 30, 50])
        self.assertEqual(result, 15)
