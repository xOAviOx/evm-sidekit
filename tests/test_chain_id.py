import unittest

from tools import chain_id


class TestChainId(unittest.TestCase):
    def test_rpc(self):
        result = chain_id.rpc(1)
        self.assertEqual(result, "0x1")

    def test_caip(self):
        result = chain_id.caip(1)
        self.assertEqual(result, "eip155:1")

    def test_legacy(self):
        result = chain_id.legacy(1)
        self.assertEqual(result, [37, 38])
