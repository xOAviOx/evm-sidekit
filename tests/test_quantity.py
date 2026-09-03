import unittest

from tools import quantity


class TestQuantity(unittest.TestCase):
    def test_integer(self):
        result = quantity.integer("0xff")
        self.assertEqual(result, 255)
