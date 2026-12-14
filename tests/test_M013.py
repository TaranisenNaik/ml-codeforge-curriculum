import unittest
from matrix_ops import dot_product

class TestM013(unittest.TestCase):
    def test_basic(self):
        self.assertAlmostEqual(dot_product([1, 2, 3], [4, 5, 6]), 32.0, places=6)
    def test_mismatch(self):
        with self.assertRaises(ValueError):
            dot_product([1, 2], [1])

if __name__ == "__main__":
    unittest.main()
