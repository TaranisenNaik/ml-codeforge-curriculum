import unittest
from losses import mean_squared_error


class TestQ08MSE(unittest.TestCase):
    def test_basic(self):
        self.assertAlmostEqual(
            mean_squared_error([3.0, -0.5, 2.0], [2.5, 0.0, 2.0]),
            0.5 / 3.0,
            places=6,
        )

    def test_perfect_prediction(self):
        self.assertAlmostEqual(mean_squared_error([1.0, 2.0], [1.0, 2.0]), 0.0, places=6)

    def test_length_mismatch_raises(self):
        with self.assertRaises(ValueError):
            mean_squared_error([1.0, 2.0], [1.0])


if __name__ == "__main__":
    unittest.main()
