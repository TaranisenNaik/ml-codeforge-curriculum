import unittest, numpy as np
from optimizers import RMSProp

class TestG010(unittest.TestCase):
    def test_step(self):
        opt = RMSProp(lr=0.1, beta=0.9, eps=1e-8)
        p = opt.step(np.array([1.0]), np.array([2.0]))
        self.assertTrue(float(p[0]) < 1.0)

if __name__ == "__main__":
    unittest.main()
