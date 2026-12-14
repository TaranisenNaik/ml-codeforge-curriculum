import unittest, numpy as np
from logistic_regression import logistic_gradient

class TestC003(unittest.TestCase):
    def test_grad(self):
        X = np.array([[1.0], [-1.0]])
        y = np.array([1.0, 0.0])
        dw, db = logistic_gradient(X, y, np.array([0.0]), 0.0)
        self.assertAlmostEqual(float(dw[0]), -0.5, places=6)
        self.assertAlmostEqual(float(db), 0.0, places=6)

if __name__ == "__main__":
    unittest.main()
