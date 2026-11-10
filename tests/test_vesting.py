import unittest

from tools import vesting


class TestVesting(unittest.TestCase):
    def test_unlocked(self):
        result = vesting.unlocked(
            {"amount": 99, "elapsed": 5, "cliff": 2, "duration": 10, "claimed": 10}
        )
        self.assertEqual(result, 49)

    def test_locked(self):
        result = vesting.locked(
            {"amount": 99, "elapsed": 5, "cliff": 2, "duration": 10, "claimed": 10}
        )
        self.assertEqual(result, 50)

    def test_available(self):
        result = vesting.available(
            {"amount": 99, "elapsed": 5, "cliff": 2, "duration": 10, "claimed": 10}
        )
        self.assertEqual(result, 39)
