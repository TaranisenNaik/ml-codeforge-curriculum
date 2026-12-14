import unittest, numpy as np
from polynomial_regression import PolynomialRegression

class TestR005(unittest.TestCase):
    def test_quadratic(self):
        X = np.array([[-2.0], [-1.0], [0.0], [1.0], [2.0], [3.0]])
        y = 2.0 * X[:, 0] ** 2 + 1.0
        model = PolynomialRegression(degree=2).fit(X, y)
        self.assertAlmostEqual(float(model.predict(np.array([[4.0]]))[0]), 33.0, places=3)

if __name__ == "__main__":
    unittest.main()
