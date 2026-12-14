import unittest, numpy as np
from optimizers import Momentum

class TestG009(unittest.TestCase):
    def test_two_steps(self):
        opt = Momentum(lr=0.1, beta=0.9)
        p = opt.step(np.array([1.0]), np.array([1.0]))
        self.assertAlmostEqual(float(p[0]), 0.9, places=6)
        p = opt.step(p, np.array([1.0]))
        self.assertAlmostEqual(float(p[0]), 0.9 - 0.1 * 1.9, places=6)

if __name__ == "__main__":
    unittest.main()
