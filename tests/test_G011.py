import unittest, numpy as np
from optimizers import Adam

class TestG011(unittest.TestCase):
    def test_first_step(self):
        opt = Adam(lr=0.1)
        p = opt.step(np.array([1.0]), np.array([1.0]))
        self.assertAlmostEqual(float(p[0]), 0.9, places=5)

if __name__ == "__main__":
    unittest.main()
