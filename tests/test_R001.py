import unittest, numpy as np
from linear_model import linear_predict

class TestR001(unittest.TestCase):
    def test_pred(self):
        out = linear_predict(np.array([[1.0, 2.0], [3.0, 4.0]]), np.array([2.0, -1.0]), 0.5)
        np.testing.assert_allclose(out, [0.5, 2.5])

if __name__ == "__main__":
    unittest.main()
