import unittest

from tools import addresses


class TestAddresses(unittest.TestCase):
    def test_valid(self):
        result = addresses.valid("0x0000000000000000000000000000000000000000")
        self.assertEqual(result, True)

    def test_short(self):
        result = addresses.short("0x0000000000000000000000000000000000000000")
        self.assertEqual(result, "0x0000…0000")
