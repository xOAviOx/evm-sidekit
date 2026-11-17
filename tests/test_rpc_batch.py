import unittest

from tools import rpc_batch


class TestRpcBatch(unittest.TestCase):
    def test_successes(self):
        result = rpc_batch.successes(
            [{"id": 2, "error": {"code": -1}}, {"id": 1, "result": 0}]
        )
        self.assertEqual(result, [[1, 0]])

    def test_failures(self):
        result = rpc_batch.failures(
            [{"id": 2, "error": {"code": -1}}, {"id": 1, "result": 0}]
        )
        self.assertEqual(result, [[2, -1]])

    def test_duplicate_ids(self):
        result = rpc_batch.duplicate_ids(
            [{"id": 2, "error": {"code": -1}}, {"id": 1, "result": 0}]
        )
        self.assertEqual(result, [])
