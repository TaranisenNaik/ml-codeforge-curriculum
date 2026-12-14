import unittest, numpy as np
from pooling import max_pool2d_backward

class TestCNN008(unittest.TestCase):
    def test_routing(self):
        dx = max_pool2d_backward(np.array([[5.0]]), np.array([[1.0, 2.0], [3.0, 4.0]]), 2, 2)
        np.testing.assert_allclose(dx, [[0.0, 0.0], [0.0, 5.0]])

if __name__ == "__main__":
    unittest.main()
