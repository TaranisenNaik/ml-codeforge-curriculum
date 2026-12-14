import unittest, numpy as np
from logistic_regression import logistic_predict_proba

class TestC001(unittest.TestCase):
    def test_zero(self):
        p = logistic_predict_proba(np.array([[0.0]]), np.array([1.0]), 0.0)
        self.assertAlmostEqual(float(p[0]), 0.5, places=6)

if __name__ == "__main__":
    unittest.main()
