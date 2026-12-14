import unittest
from regression_losses import huber_loss

class TestL007(unittest.TestCase):
    def test_basic(self):
        self.assertAlmostEqual(huber_loss([0.0, 0.0], [0.5, 2.0], delta=1.0), (0.125 + 1.5) / 2, places=6)

if __name__ == "__main__":
    unittest.main()
