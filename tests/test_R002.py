import unittest, numpy as np
from linear_model import linear_regression_cost

class TestR002(unittest.TestCase):
    def test_zero_cost(self):
        X = np.array([[1.0], [2.0], [3.0]])
        y = np.array([3.0, 5.0, 7.0])
        self.assertAlmostEqual(linear_regression_cost(X, y, np.array([2.0]), 1.0), 0.0, places=6)

if __name__ == "__main__":
    unittest.main()
