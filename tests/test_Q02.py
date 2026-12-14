import unittest
from math_utils import calculate_variance


class TestQ02Variance(unittest.TestCase):
    def test_population_variance(self):
        self.assertAlmostEqual(
            calculate_variance([2.0, 4.0, 4.0, 4.0, 5.0, 5.0, 7.0, 9.0]),
            4.0,
            places=6,
        )

    def test_sample_variance(self):
        self.assertAlmostEqual(
            calculate_variance([2.0, 4.0, 4.0, 4.0, 5.0, 5.0, 7.0, 9.0], ddof=1),
            32.0 / 7.0,
            places=6,
        )

    def test_constant_values(self):
        self.assertAlmostEqual(calculate_variance([5.0, 5.0, 5.0]), 0.0, places=6)

    def test_invalid_ddof_raises(self):
        with self.assertRaises(ValueError):
            calculate_variance([1.0], ddof=1)


if __name__ == "__main__":
    unittest.main()
