import unittest
from math_utils import calculate_std

class TestM005(unittest.TestCase):
    def test_pop(self):
        self.assertAlmostEqual(calculate_std([2, 4, 4, 4, 5, 5, 7, 9]), 2.0, places=6)
    def test_zero(self):
        self.assertAlmostEqual(calculate_std([5.0, 5.0, 5.0]), 0.0, places=6)

if __name__ == "__main__":
    unittest.main()
