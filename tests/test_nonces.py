import unittest

from tools import nonces


class TestNonces(unittest.TestCase):
    def test_duplicates(self):
        result = nonces.duplicates([8, 6, 6, 9])
        self.assertEqual(result, [6])

    def test_gaps(self):
        result = nonces.gaps([8, 6, 6, 9])
        self.assertEqual(result, [[7, 7]])

    def test_first_gap(self):
        result = nonces.first_gap([8, 6, 6, 9])
        self.assertEqual(result, 7)
