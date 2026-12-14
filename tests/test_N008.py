import unittest, numpy as np
from regularization import dropout_backward

class TestN008(unittest.TestCase):
    def test_backward(self):
        dX = dropout_backward(np.array([1.0, 2.0]), np.array([0.0, 2.0]))
        np.testing.assert_allclose(dX, [0.0, 4.0])

if __name__ == "__main__":
    unittest.main()
