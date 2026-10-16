import unittest

from tools import wei


class TestWei(unittest.TestCase):
    def test_gwei(self):
        result = wei.gwei(1000000000)
        self.assertEqual(result, "1.000000000")

    def test_ether(self):
        result = wei.ether(1000000000)
        self.assertEqual(result, "0.000000001000000000")

    def test_split(self):
        result = wei.split(1000000000)
        self.assertEqual(result, [0, 1000000000])
