import unittest

from tools import abi_text


class TestAbiText(unittest.TestCase):
    def test_length(self):
        result = abi_text.length("hi")
        self.assertEqual(result, 2)
