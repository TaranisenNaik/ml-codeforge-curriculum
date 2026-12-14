import unittest, numpy as np
from layers import dense_forward

class TestN002(unittest.TestCase):
    def test_forward(self):
        X = np.array([[1.0, 2.0]])
        W = np.array([[1.0, 0.0], [0.0, 2.0]])
        b = np.array([0.5, -0.5])
        np.testing.assert_allclose(dense_forward(X, W, b), [[1.5, 3.5]])

if __name__ == "__main__":
    unittest.main()
