import unittest
from matrix_ops import matrix_inverse

class TestM012(unittest.TestCase):
    def test_2x2(self):
        inv = matrix_inverse([[4.0, 7.0], [2.0, 6.0]])
        exp = [[0.6, -0.7], [-0.2, 0.4]]
        for r in range(2):
            for c in range(2):
                self.assertAlmostEqual(inv[r][c], exp[r][c], places=5)
    def test_singular_raises(self):
        with self.assertRaises(ValueError):
            matrix_inverse([[1.0, 2.0], [2.0, 4.0]])

if __name__ == "__main__":
    unittest.main()
