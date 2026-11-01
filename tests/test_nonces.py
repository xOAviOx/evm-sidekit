import unittest

from tools import nonces


class TestNonces(unittest.TestCase):
    def test_duplicates(self):
        result = nonces.duplicates([8, 6, 6, 9])
        self.assertEqual(result, [6])
