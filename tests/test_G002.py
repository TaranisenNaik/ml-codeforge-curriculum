import unittest
from regression_gradients import mse_gradient

class TestG002(unittest.TestCase):
    def test_grad(self):
        g = mse_gradient([1.0, 2.0], [2.0, 4.0])
        self.assertAlmostEqual(g[0], 1.0, places=6)
        self.assertAlmostEqual(g[1], 2.0, places=6)

if __name__ == "__main__":
    unittest.main()
