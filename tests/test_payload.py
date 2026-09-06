import unittest

from tools import payload


class TestPayload(unittest.TestCase):
    def test_octets(self):
        result = payload.octets("0x41004200")
        self.assertEqual(result, [65, 0, 66, 0])
