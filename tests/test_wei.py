import unittest

from tools import wei


class TestWei(unittest.TestCase):
    def test_gwei(self):
        result = wei.gwei(1000000000)
        self.assertEqual(result, "1.000000000")
