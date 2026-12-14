import unittest, numpy as np
from convolution import conv2d

class TestCNN001(unittest.TestCase):
    def test_valid(self):
        out = conv2d(np.ones((3, 3)), np.ones((2, 2)))
        np.testing.assert_allclose(out, [[4.0, 4.0], [4.0, 4.0]])

if __name__ == "__main__":
    unittest.main()
