import unittest, numpy as np
from mlp import MLP

class TestN014(unittest.TestCase):
    def test_fit_nonlinear(self):
        X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]], dtype=float)
        y = np.array([[0.0], [1.0], [1.0], [0.0]])
        mlp = MLP(2, 8, 1, lr=0.1, seed=42).fit(X, y, epochs=2000)
        preds = mlp.predict(X)
        self.assertTrue(float(np.mean((preds - y) ** 2)) < 0.05)

if __name__ == "__main__":
    unittest.main()
