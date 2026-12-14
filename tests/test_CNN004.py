import unittest, numpy as np
from pooling import max_pool2d

class TestCNN004(unittest.TestCase):
    def test_max(self):
        x = np.array([[1, 2, 5, 6], [3, 4, 7, 8], [9, 1, 2, 3], [0, 2, 4, 1]], dtype=float)
        np.testing.assert_allclose(max_pool2d(x, 2, 2), [[4.0, 8.0], [9.0, 4.0]])

if __name__ == "__main__":
    unittest.main()
