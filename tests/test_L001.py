import unittest
from regression_losses import mse_loss

class TestL001(unittest.TestCase):
    def test_basic(self):
        self.assertAlmostEqual(mse_loss([3.0, -0.5, 2.0], [2.5, 0.0, 2.0]), 0.5 / 3.0, places=6)
    def test_mismatch(self):
        with self.assertRaises(ValueError):
            mse_loss([1.0], [1.0, 2.0])

if __name__ == "__main__":
    unittest.main()
