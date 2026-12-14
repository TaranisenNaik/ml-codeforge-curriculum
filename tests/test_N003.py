import unittest, numpy as np
from layers import dense_backward

class TestN003(unittest.TestCase):
    def test_shapes_and_values(self):
        X = np.array([[1.0, 2.0], [3.0, 4.0]])
        W = np.array([[1.0], [2.0]])
        dZ = np.array([[1.0], [1.0]])
        dX, dW, db = dense_backward(dZ, X, W)
        np.testing.assert_allclose(dX, [[1.0, 2.0], [1.0, 2.0]])
        np.testing.assert_allclose(dW, [[4.0], [6.0]])
        np.testing.assert_allclose(db, [2.0])

if __name__ == "__main__":
    unittest.main()
