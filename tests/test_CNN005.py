import unittest, numpy as np
from pooling import avg_pool2d

class TestCNN005(unittest.TestCase):
    def test_avg(self):
        np.testing.assert_allclose(avg_pool2d(np.array([[1.0, 2.0], [3.0, 4.0]]), 2, 2), [[2.5]])

if __name__ == "__main__":
    unittest.main()
