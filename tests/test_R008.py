import unittest, numpy as np
from regularization import ElasticNet

class TestR008(unittest.TestCase):
    def test_fit_predict(self):
        X = np.array([[1.0], [2.0], [3.0], [4.0]])
        y = np.array([3.0, 5.0, 7.0, 9.0])
        m = ElasticNet(alpha=0.01, l1_ratio=0.5, lr=0.05, epochs=1000).fit(X, y)
        self.assertAlmostEqual(float(m.predict(np.array([[5.0]]))[0]), 11.0, delta=0.5)

if __name__ == "__main__":
    unittest.main()
