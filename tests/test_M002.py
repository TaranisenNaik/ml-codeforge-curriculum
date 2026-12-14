import unittest
from math_utils import calculate_weighted_mean

class TestM002(unittest.TestCase):
    def test_weighted(self):
        self.assertAlmostEqual(calculate_weighted_mean([10.0, 20.0], [1.0, 3.0]), 17.5, places=6)
    def test_equal_weights(self):
        self.assertAlmostEqual(calculate_weighted_mean([2.0, 4.0, 6.0], [1.0, 1.0, 1.0]), 4.0, places=6)
    def test_zero_weight_sum_raises(self):
        with self.assertRaises(ValueError):
            calculate_weighted_mean([1.0, 2.0], [0.0, 0.0])

if __name__ == "__main__":
    unittest.main()
