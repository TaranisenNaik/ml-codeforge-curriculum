import unittest
from math_utils import calculate_mean


class TestQ01Mean(unittest.TestCase):
    def test_basic(self):
        self.assertAlmostEqual(calculate_mean([1.0, 2.0, 3.0, 4.0]), 2.5, places=6)

    def test_negative_and_zero(self):
        self.assertAlmostEqual(calculate_mean([-5.0, 0.0, 5.0]), 0.0, places=6)

    def test_single_element(self):
        self.assertAlmostEqual(calculate_mean([42.0]), 42.0, places=6)

    def test_empty_raises(self):
        with self.assertRaises(ValueError):
            calculate_mean([])


if __name__ == "__main__":
    unittest.main()
