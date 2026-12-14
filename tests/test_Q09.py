import unittest
from losses import mean_absolute_error


class TestQ09MAE(unittest.TestCase):
    def test_basic(self):
        self.assertAlmostEqual(
            mean_absolute_error([3.0, -0.5, 2.0], [2.5, 0.0, 2.0]),
            1.0 / 3.0,
            places=6,
        )

    def test_perfect_prediction(self):
        self.assertAlmostEqual(mean_absolute_error([1.0, 2.0], [1.0, 2.0]), 0.0, places=6)

    def test_length_mismatch_raises(self):
        with self.assertRaises(ValueError):
            mean_absolute_error([1.0], [1.0, 2.0])


if __name__ == "__main__":
    unittest.main()
