import unittest
from regression_losses import rmse_loss

class TestL003(unittest.TestCase):
    def test_basic(self):
        self.assertAlmostEqual(rmse_loss([1.0, 3.0], [3.0, 5.0]), 2.0, places=6)

if __name__ == "__main__":
    unittest.main()
