import unittest

from reference import find, records


class ReferenceTests(unittest.TestCase):
    def test_consistency(self):
        seen = set()
        for row in records():
            self.assertNotIn(row["id"], seen)
            seen.add(row["id"])
            self.assertEqual(hex(row["id"]), row["hex_id"])
            self.assertIsInstance(row["decimals"], int)
            self.assertTrue(row["name"])
        self.assertEqual(len(seen), 2986)

    def test_queries(self):
        self.assertEqual(list(find("0x89")), list(find("137")))
        self.assertEqual(list(find("137"))[0]["name"], "Polygon Mainnet")
        self.assertEqual(list(find("1"))[0]["name"], "Ethereum Mainnet")
        self.assertTrue(list(find("arbitrum one")))
        self.assertEqual(list(find("9999999999999999999999")), [])
