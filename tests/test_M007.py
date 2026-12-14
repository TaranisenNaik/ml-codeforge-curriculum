import unittest
from statistics import calculate_correlation

class TestM007(unittest.TestCase):
    def test_perfect_pos(self):
        self.assertAlmostEqual(calculate_correlation([1, 2, 3, 4], [2, 4, 6, 8]), 1.0, places=6)
    def test_perfect_neg(self):
        self.assertAlmostEqual(calculate_correlation([1, 2, 3, 4], [8, 6, 4, 2]), -1.0, places=6)
    def test_zero_std_raises(self):
        with self.assertRaises(ValueError):
            calculate_correlation([1, 1, 1], [1, 2, 3])

if __name__ == "__main__":
    unittest.main()
