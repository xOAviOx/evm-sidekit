import unittest

from tools import payload


class TestPayload(unittest.TestCase):
    def test_octets(self):
        result = payload.octets("0x41004200")
        self.assertEqual(result, [65, 0, 66, 0])

    def test_zeros(self):
        result = payload.zeros("0x41004200")
        self.assertEqual(result, 2)

    def test_size(self):
        result = payload.size("0x41004200")
        self.assertEqual(result, 4)
