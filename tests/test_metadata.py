import unittest

from tools import metadata


class TestMetadata(unittest.TestCase):
    def test_incomplete(self):
        result = metadata.incomplete(
            {
                "attributes": [
                    {"trait_type": "Size", "value": 4},
                    {"trait_type": "Size", "value": 5},
                    {},
                ]
            }
        )
        self.assertEqual(result, [2])

    def test_names(self):
        result = metadata.names(
            {
                "attributes": [
                    {"trait_type": "Size", "value": 4},
                    {"trait_type": "Size", "value": 5},
                    {},
                ]
            }
        )
        self.assertEqual(result, ["Size"])

    def test_repeated(self):
        result = metadata.repeated(
            {
                "attributes": [
                    {"trait_type": "Size", "value": 4},
                    {"trait_type": "Size", "value": 5},
                    {},
                ]
            }
        )
        self.assertEqual(result, ["Size"])
