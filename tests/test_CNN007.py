import unittest, numpy as np
from convolution import conv2d, conv2d_backward

class TestCNN007(unittest.TestCase):
    def test_grad_check(self):
        img = np.arange(9, dtype=float).reshape(3, 3)
        ker = np.array([[1.0, 2.0], [3.0, 4.0]])
        dout = np.ones((2, 2))
        d_img, d_ker = conv2d_backward(dout, img, ker)
        eps = 1e-5
        k2 = ker.copy(); k2[0, 1] += eps
        k1 = ker.copy(); k1[0, 1] -= eps
        num = (np.sum(conv2d(img, k2)) - np.sum(conv2d(img, k1))) / (2 * eps)
        self.assertAlmostEqual(float(d_ker[0, 1]), float(num), places=4)

if __name__ == "__main__":
    unittest.main()
