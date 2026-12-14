import unittest
from math_utils import calculate_median

class TestM003(unittest.TestCase):
    def test_odd(self):
        self.assertAlmostEqual(calculate_median([3.0, 1.0, 2.0]), 2.0, places=6)
    def test_even(self):
        self.assertAlmostEqual(calculate_median([4.0, 1.0, 3.0, 2.0]), 2.5, places=6)
    def test_empty_raises(self):
        with self.assertRaises(ValueError):
            calculate_median([])

if __name__ == "__main__":
    unittest.main()
