import unittest, numpy as np
from regularization import LassoRegression

class TestR007(unittest.TestCase):
    def test_fit_predict(self):
        X = np.array([[1.0], [2.0], [3.0], [4.0]])
        y = np.array([2.0, 4.0, 6.0, 8.0])
        m = LassoRegression(alpha=0.01, lr=0.05, epochs=1000).fit(X, y)
        self.assertAlmostEqual(float(m.predict(np.array([[5.0]]))[0]), 10.0, delta=0.5)

if __name__ == "__main__":
    unittest.main()
