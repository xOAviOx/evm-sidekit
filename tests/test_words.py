import unittest

from tools import words


class TestWords(unittest.TestCase):
    def test_encode(self):
        result = words.encode(42)
        self.assertEqual(result, "0x" + "0" * 62 + "2a")

    def test_octets(self):
        result = words.octets(42)
        self.assertEqual(result, [0] * 31 + [42])

    def test_signed(self):
        result = words.signed(42)
        self.assertEqual(result, 42)

    def test_halves(self):
        result = words.halves(513)
        self.assertEqual(result, [0, 513])

    def test_flags(self):
        result = words.flags(513)
        self.assertEqual(result, [0, 9])

    def test_minimal(self):
        result = words.minimal(513)
        self.assertEqual(result, "0x0201")
