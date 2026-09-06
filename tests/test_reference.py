import unittest

from reference import find, records, related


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
        self.assertEqual(next(find("137"))["name"], "Polygon Mainnet")
        self.assertEqual(next(find("1"))["name"], "Ethereum Mainnet")
        self.assertTrue(list(find("arbitrum one")))
        self.assertEqual(list(find("9999999999999999999999")), [])

    def test_coin_type(self):
        rows = list(related("60"))
        self.assertIn(1, [r["id"] for r in rows])
        self.assertEqual(list(related("999999999999")), [])
