import unittest
from regression_losses import mae_loss

class TestL002(unittest.TestCase):
    def test_basic(self):
        self.assertAlmostEqual(mae_loss([3.0, -0.5, 2.0], [2.5, 0.0, 2.0]), 1.0 / 3.0, places=6)

if __name__ == "__main__":
    unittest.main()
