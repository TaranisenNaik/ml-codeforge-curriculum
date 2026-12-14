import unittest, numpy as np
from linear_model import MultipleLinearRegression

class TestR004(unittest.TestCase):
    def test_multifeature(self):
        X = np.array([[1, 1], [1, 2], [2, 2], [2, 3]], dtype=float)
        y = 1.0 + 2.0 * X[:, 0] + 3.0 * X[:, 1]
        model = MultipleLinearRegression().fit(X, y)
        pred = model.predict(np.array([[3.0, 5.0]]))
        self.assertAlmostEqual(float(pred[0]), 22.0, places=4)

if __name__ == "__main__":
    unittest.main()
