import unittest
from math_utils import calculate_mean

class TestM001(unittest.TestCase):
    def test_basic(self):
        self.assertAlmostEqual(calculate_mean([1.0, 2.0, 3.0, 4.0]), 2.5, places=6)
    def test_negative(self):
        self.assertAlmostEqual(calculate_mean([-4.0, 0.0, 4.0]), 0.0, places=6)
    def test_empty_raises(self):
        with self.assertRaises(ValueError):
            calculate_mean([])

if __name__ == "__main__":
    unittest.main()
