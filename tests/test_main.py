import unittest
from src.main import add, subtract


class TestMathFunctions(unittest.TestCase):

    def test_add(self):
        self.assertEqual(add(10, 20), 50)

    def test_subtract(self):
        self.assertEqual(subtract(20, 10), 10)

    def test_add_zero(self):
        self.assertEqual(add(10, 0), 10)


if __name__ == "__main__":
    unittest.main()