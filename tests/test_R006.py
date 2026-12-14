import unittest, numpy as np
from regularization import RidgeRegression

class TestR006(unittest.TestCase):
    def test_shrinkage(self):
        X = np.array([[1.0], [2.0], [3.0], [4.0]])
        y = np.array([2.0, 4.0, 6.0, 8.0])
        m0 = RidgeRegression(alpha=0.0, lr=0.05, epochs=1000).fit(X, y)
        m1 = RidgeRegression(alpha=5.0, lr=0.01, epochs=1000).fit(X, y)
        self.assertTrue(np.linalg.norm(m1.weights) < np.linalg.norm(m0.weights))

if __name__ == "__main__":
    unittest.main()
