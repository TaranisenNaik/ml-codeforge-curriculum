import unittest
from matrix_ops import matrix_determinant

class TestM011(unittest.TestCase):
    def test_2x2(self):
        self.assertAlmostEqual(matrix_determinant([[1, 2], [3, 4]]), -2.0, places=6)
    def test_3x3(self):
        self.assertAlmostEqual(matrix_determinant([[6, 1, 1], [4, -2, 5], [2, 8, 7]]), -306.0, places=5)
    def test_non_square_raises(self):
        with self.assertRaises(ValueError):
            matrix_determinant([[1, 2, 3], [4, 5, 6]])

if __name__ == "__main__":
    unittest.main()
