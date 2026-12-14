import unittest
from statistics import calculate_covariance

class TestM006(unittest.TestCase):
    def test_positive(self):
        self.assertAlmostEqual(calculate_covariance([1.0, 2.0, 3.0], [2.0, 4.0, 6.0]), 4.0 / 3.0, places=6)
    def test_sample(self):
        self.assertAlmostEqual(calculate_covariance([1.0, 2.0, 3.0], [2.0, 4.0, 6.0], ddof=1), 2.0, places=6)
    def test_mismatch_raises(self):
        with self.assertRaises(ValueError):
            calculate_covariance([1.0, 2.0], [1.0])

if __name__ == "__main__":
    unittest.main()
