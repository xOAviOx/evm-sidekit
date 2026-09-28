import unittest

from tools import words


class TestWords(unittest.TestCase):
    def test_encode(self):
        result = words.encode(42)
        self.assertEqual(result, "0x" + "0" * 62 + "2a")
