import math, unittest, numpy as np
from logistic_regression import logistic_loss

class TestC002(unittest.TestCase):
    def test_zero_weights(self):
        X = np.array([[1.0], [-1.0]])
        y = np.array([1, 0])
        self.assertAlmostEqual(logistic_loss(X, y, np.array([0.0]), 0.0), math.log(2.0), places=5)

if __name__ == "__main__":
    unittest.main()
