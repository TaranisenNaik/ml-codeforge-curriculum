import unittest, numpy as np
from convolution import conv2d_strided

class TestCNN003(unittest.TestCase):
    def test_stride2(self):
        out = conv2d_strided(np.ones((4, 4)), np.ones((2, 2)), stride=2, padding=0)
        self.assertEqual(out.shape, (2, 2))
        np.testing.assert_allclose(out, [[4.0, 4.0], [4.0, 4.0]])

if __name__ == "__main__":
    unittest.main()
