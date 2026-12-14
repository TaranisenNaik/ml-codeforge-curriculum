import unittest
from math_utils import calculate_variance

class TestM004(unittest.TestCase):
    def test_pop(self):
        self.assertAlmostEqual(calculate_variance([2, 4, 4, 4, 5, 5, 7, 9]), 4.0, places=6)
    def test_sample(self):
        self.assertAlmostEqual(calculate_variance([2, 4, 4, 4, 5, 5, 7, 9], ddof=1), 32.0 / 7.0, places=6)
    def test_invalid_raises(self):
        with self.assertRaises(ValueError):
            calculate_variance([1.0], ddof=1)

if __name__ == "__main__":
    unittest.main()
