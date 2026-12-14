import unittest
from math_utils import calculate_std


class TestQ03Std(unittest.TestCase):
    def test_population_std(self):
        self.assertAlmostEqual(
            calculate_std([2.0, 4.0, 4.0, 4.0, 5.0, 5.0, 7.0, 9.0]),
            2.0,
            places=6,
        )

    def test_constant_std(self):
        self.assertAlmostEqual(calculate_std([3.0, 3.0, 3.0]), 0.0, places=6)

    def test_sample_std(self):
        self.assertAlmostEqual(calculate_std([1.0, 3.0], ddof=1), 2.0 ** 0.5, places=6)


if __name__ == "__main__":
    unittest.main()
