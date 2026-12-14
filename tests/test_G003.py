import unittest
from regression_gradients import mae_gradient

class TestG003(unittest.TestCase):
    def test_grad(self):
        g = mae_gradient([1.0, 2.0], [3.0, 1.0])
        self.assertAlmostEqual(g[0], 0.5, places=6)
        self.assertAlmostEqual(g[1], -0.5, places=6)

if __name__ == "__main__":
    unittest.main()
