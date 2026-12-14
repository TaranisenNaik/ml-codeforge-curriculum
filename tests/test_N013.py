import unittest, numpy as np
from backpropagation import two_layer_backprop

class TestN013(unittest.TestCase):
    def test_grad_check(self):
        rng = np.random.default_rng(0)
        X = rng.normal(size=(4, 3))
        y = rng.normal(size=(4, 1))
        W1 = rng.normal(size=(3, 5))
        b1 = np.zeros(5)
        W2 = rng.normal(size=(5, 1))
        b2 = np.zeros(1)
        loss, dW1, db1, dW2, db2 = two_layer_backprop(X, y, W1, b1, W2, b2)
        eps = 1e-5
        W2p = W2.copy(); W2p[0, 0] += eps
        W2m = W2.copy(); W2m[0, 0] -= eps
        lp = two_layer_backprop(X, y, W1, b1, W2p, b2)[0]
        lm = two_layer_backprop(X, y, W1, b1, W2m, b2)[0]
        self.assertAlmostEqual(float(dW2[0, 0]), (lp - lm) / (2 * eps), places=4)

if __name__ == "__main__":
    unittest.main()
