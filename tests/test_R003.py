import unittest, numpy as np
from linear_model import LinearRegressionGD

class TestR003(unittest.TestCase):
    def test_fit(self):
        X = np.array([[1.0], [2.0], [3.0], [4.0]])
        y = np.array([3.0, 5.0, 7.0, 9.0])
        model = LinearRegressionGD(lr=0.05, epochs=1500).fit(X, y)
        pred = model.predict(np.array([[5.0]]))
        self.assertAlmostEqual(float(pred[0]), 11.0, places=2)

if __name__ == "__main__":
    unittest.main()
