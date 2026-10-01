import unittest

from tools import abi_text


class TestAbiText(unittest.TestCase):
    def test_length(self):
        result = abi_text.length("hi")
        self.assertEqual(result, 2)

    def test_padded(self):
        result = abi_text.padded("hi")
        self.assertEqual(result, "6869" + "00" * 30)

    def test_body(self):
        result = abi_text.body("hi")
        self.assertEqual(result, "0x" + "0" * 63 + "26869" + "00" * 30)
