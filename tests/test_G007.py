import unittest, numpy as np
from optimizers import SGD

class TestG007(unittest.TestCase):
    def test_step(self):
        opt = SGD(lr=0.1)
        out = opt.step(np.array([1.0, 2.0]), np.array([2.0, -4.0]))
        np.testing.assert_allclose(out, [0.8, 2.4])

if __name__ == "__main__":
    unittest.main()
