import unittest

from tools import transfers


class TestTransfers(unittest.TestCase):
    def test_volume(self):
        result = transfers.volume([["a", "b", 5], ["b", "a", 2]])
        self.assertEqual(result, 7)

    def test_participants(self):
        result = transfers.participants([["a", "b", 5], ["b", "a", 2]])
        self.assertEqual(result, ["a", "b"])

    def test_net(self):
        result = transfers.net([["a", "b", 5], ["b", "a", 2]])
        self.assertEqual(result, {"a": -3, "b": 3})
