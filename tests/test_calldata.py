import unittest

from tools import calldata


class TestCalldata(unittest.TestCase):
    def test_selector(self):
        result = calldata.selector(
            "0x70a082310000000000000000000000000000000000000000000000000000000000000001"
        )
        self.assertEqual(result, "0x70a08231")

    def test_arguments(self):
        result = calldata.arguments(
            "0x70a082310000000000000000000000000000000000000000000000000000000000000001"
        )
        self.assertEqual(result, "0x" + "0" * 63 + "1")

    def test_words(self):
        result = calldata.words(
            "0x70a082310000000000000000000000000000000000000000000000000000000000000001"
        )
        self.assertEqual(result, ["0x" + "0" * 63 + "1"])
