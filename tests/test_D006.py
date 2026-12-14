import unittest, numpy as np
from transformer import residual_add

class TestD006(unittest.TestCase):
    def test_add(self):
        np.testing.assert_allclose(residual_add(np.array([1.0, 2.0]), np.array([3.0, -1.0])), [4.0, 1.0])

if __name__ == "__main__":
    unittest.main()
