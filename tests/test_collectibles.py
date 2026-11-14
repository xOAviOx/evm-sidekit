import unittest

from tools import collectibles


class TestCollectibles(unittest.TestCase):
    def test_identifier(self):
        result = collectibles.identifier({"id": 15, "template": "items/{id}"})
        self.assertEqual(result, "0" * 63 + "f")

    def test_uri(self):
        result = collectibles.uri({"id": 15, "template": "items/{id}"})
        self.assertEqual(result, "items/" + "0" * 63 + "f")

    def test_filename(self):
        result = collectibles.filename({"id": 15, "template": "items/{id}"})
        self.assertEqual(result, "0" * 63 + "f")
